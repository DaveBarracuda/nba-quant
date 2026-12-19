"""Calibración point-in-time de los puntos por equipo del modelo hacia la línea de cierre.

Para cada partido con cuota, el mercado implica los puntos de cada equipo:
    local = (total − spread_local) / 2,   visitante = (total + spread_local) / 2.
Con filas equipo-partido ESTRICTAMENTE anteriores a la fecha (ventana WINDOW_DAYS) se ajustan
dos componentes y se mezclan (W_MODEL):

A. Corrección del modelo (vida media 5 d, λ 0.01, pérdida de Huber δ 1.5):
    mercado − modelo = c + h·local + β_f·(pf − PIVOT) + β_a·(pa − PIVOT)
                       + b·b2b + b'·b2b_rival + o[equipo] + d[rival]
B. Ratings de mercado sin modelo (vida media 1 d, λ 0.01, mínimos cuadrados):
    mercado = c + h·local + b·b2b + b'·b2b_rival + o[equipo] + d[rival]

puntos = W_MODEL·A + (1 − W_MODEL)·B.  pf / pa = puntos del modelo a favor / en contra; b2b = el
equipo jugó el día anterior; o, d = ataque y defensa de cada equipo.

Elegido SÓLO con el walk-forward de tuning (dic-2025→jun-2026, 930 partidos) entre 4 familias
(corrección del modelo, ratings de mercado puros, GBM apilado, mezcla) y >250 combinaciones.
Validación 2026-27 (317 partidos): MAE puntos por equipo vs mercado 2.62 → 1.71, margen
2.97 → 2.05, total 4.36 → 2.83 (docs/market_calibration.md).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from nba_quant.logging_utils import get_logger

log = get_logger("market_calibration")

HALF_LIFE_DAYS = 5.0
LAMBDA_TEAM = 0.01
HUBER_DELTA = 1.5
RATINGS_HALF_LIFE_DAYS = 1.0
RATINGS_LAMBDA_TEAM = 0.01
W_MODEL = 0.9
LAMBDA_GLOBAL = 1e-3
HUBER_ITERATIONS = 5
PIVOT_PTS = 112.0
WINDOW_DAYS = 60  # con vida media de 5 días, lo anterior pesa < 0.03%
MAX_SHIFT_PTS = 12.0  # tope de la corrección por equipo (protección ante datos raros)
N_GLOBAL = 6


@dataclass(frozen=True)
class CalibrationState:
    """Coeficientes de un componente: globales (c, h, β_f, β_a, b, b') y por equipo."""

    beta_global: tuple[float, ...] = (0.0,) * N_GLOBAL
    offense: dict[str, float] = field(default_factory=dict)
    defense: dict[str, float] = field(default_factory=dict)
    n_games: int = 0


@dataclass(frozen=True)
class MarketCalibration:
    model: CalibrationState = field(default_factory=CalibrationState)  # A: corrección del modelo
    ratings: CalibrationState = field(default_factory=CalibrationState)  # B: ratings de mercado

    @property
    def n_games(self) -> int:
        return self.model.n_games


def team_rows(preds: pd.DataFrame) -> pd.DataFrame:
    """Una fila por equipo-partido con puntos del modelo (pf, pa), del mercado (y) y back-to-back.
    `home_b2b` / `away_b2b` son opcionales (0 si faltan)."""
    p = preds.dropna(subset=["exp_margin", "exp_total", "market_spread", "market_total"])
    date = pd.to_datetime(p["game_date"])
    hb = p["home_b2b"].fillna(0).astype(float) if "home_b2b" in p.columns else pd.Series(0.0, index=p.index)
    ab = p["away_b2b"].fillna(0).astype(float) if "away_b2b" in p.columns else pd.Series(0.0, index=p.index)
    h_mod, a_mod = (p["exp_total"] + p["exp_margin"]) / 2, (p["exp_total"] - p["exp_margin"]) / 2
    h_mkt, a_mkt = (p["market_total"] - p["market_spread"]) / 2, (p["market_total"] + p["market_spread"]) / 2
    home = pd.DataFrame({"date": date, "team": p["home"], "opp": p["away"], "is_home": 1.0,
                         "pf": h_mod, "pa": a_mod, "b2b": hb, "opp_b2b": ab, "y": h_mkt})
    away = pd.DataFrame({"date": date, "team": p["away"], "opp": p["home"], "is_home": 0.0,
                         "pf": a_mod, "pa": h_mod, "b2b": ab, "opp_b2b": hb, "y": a_mkt})
    return pd.concat([home, away], ignore_index=True).sort_values("date", kind="stable").reset_index(drop=True)


def _global_features(is_home: np.ndarray, pf: np.ndarray, pa: np.ndarray, b2b: np.ndarray,
                     opp_b2b: np.ndarray) -> np.ndarray:
    return np.column_stack([np.ones(len(pf)), is_home, pf - PIVOT_PTS, pa - PIVOT_PTS, b2b, opp_b2b])


def _solve(x: np.ndarray, y: np.ndarray, w0: np.ndarray, pen: np.ndarray, huber: float | None) -> np.ndarray:
    """Ridge ponderado; con `huber`, pérdida de Huber por mínimos cuadrados reponderados (IRLS)."""
    w = w0
    beta = np.zeros(x.shape[1])
    for _ in range(HUBER_ITERATIONS if huber else 1):
        xw = x * w[:, None]
        beta = np.linalg.solve(x.T @ xw + np.diag(pen), xw.T @ y)
        if huber:
            r = np.abs(y - x @ beta)
            w = w0 * np.where(r <= huber, 1.0, huber / np.maximum(r, 1e-9))
    return beta


def fit_state(rows: pd.DataFrame, half_life: float = HALF_LIFE_DAYS, lam_team: float = LAMBDA_TEAM,
              huber: float | None = HUBER_DELTA) -> CalibrationState:
    """Ajuste de un componente sobre `rows` (todas anteriores a la fecha). El objetivo es y − pf:
    con pf = pa = 0 el componente son ratings de mercado puros."""
    if rows.empty:
        return CalibrationState()
    teams = sorted(set(rows["team"]) | set(rows["opp"]))
    idx = {t: i for i, t in enumerate(teams)}
    n, nt = len(rows), len(teams)
    g = _global_features(rows["is_home"].to_numpy(), rows["pf"].to_numpy(), rows["pa"].to_numpy(),
                         rows["b2b"].to_numpy(), rows["opp_b2b"].to_numpy())
    o = np.zeros((n, nt))
    d = np.zeros((n, nt))
    o[np.arange(n), rows["team"].map(idx).to_numpy()] = 1.0
    d[np.arange(n), rows["opp"].map(idx).to_numpy()] = 1.0
    x = np.hstack([g, o, d])
    y = (rows["y"] - rows["pf"]).to_numpy()
    age = (rows["date"].max() - rows["date"]).dt.days.to_numpy(dtype=float)
    pen = np.full(x.shape[1], lam_team)
    pen[:N_GLOBAL] = LAMBDA_GLOBAL
    beta = _solve(x, y, 0.5 ** (age / half_life), pen, huber)
    return CalibrationState(tuple(float(b) for b in beta[:N_GLOBAL]),
                            {t: float(beta[N_GLOBAL + i]) for t, i in idx.items()},
                            {t: float(beta[N_GLOBAL + nt + i]) for t, i in idx.items()},
                            int(n // 2))


def fit_calibration(rows: pd.DataFrame) -> MarketCalibration:
    model = fit_state(rows)
    ratings = fit_state(rows.assign(pf=0.0, pa=0.0), RATINGS_HALF_LIFE_DAYS, RATINGS_LAMBDA_TEAM, None)
    return MarketCalibration(model, ratings)


def _component(st: CalibrationState, team: str, opp: str, is_home: float, pf: float, pa: float,
               b2b: float, opp_b2b: float) -> float:
    g = _global_features(np.array([is_home]), np.array([pf]), np.array([pa]), np.array([b2b]),
                         np.array([opp_b2b]))[0]
    return float(np.dot(g, st.beta_global)) + st.offense.get(team, 0.0) + st.defense.get(opp, 0.0)


class TeamPointsCalibrator:
    """`preds`: game_date, home, away, exp_margin, exp_total (modelo, local), market_spread
    (local), market_total y, opcionales, home_b2b / away_b2b. Filas sin cuota se ignoran."""

    def __init__(self, preds: pd.DataFrame) -> None:
        self.rows = team_rows(preds)
        self._cache: dict[pd.Timestamp, MarketCalibration] = {}

    def state(self, before: pd.Timestamp | None = None) -> MarketCalibration:
        key = pd.Timestamp(before) if before is not None else pd.Timestamp.max
        if key not in self._cache:
            past = self.rows if before is None else self.rows[self.rows["date"] < key]
            if before is not None:
                past = past[past["date"] >= key - pd.Timedelta(days=WINDOW_DAYS)]
            self._cache[key] = fit_calibration(past)
        return self._cache[key]

    @staticmethod
    def _team_points(st: MarketCalibration, team: str, opp: str, is_home: float, pf: float, pa: float,
                     b2b: float, opp_b2b: float) -> float:
        shift = float(np.clip(_component(st.model, team, opp, is_home, pf, pa, b2b, opp_b2b),
                              -MAX_SHIFT_PTS, MAX_SHIFT_PTS))
        model_pts = pf + shift
        known = team in st.ratings.offense and opp in st.ratings.defense
        if st.ratings.n_games == 0 or not known:  # sin ratings de mercado para el cruce: sólo A
            return model_pts
        ratings_pts = _component(st.ratings, team, opp, is_home, 0.0, 0.0, b2b, opp_b2b)
        ratings_pts = float(np.clip(ratings_pts, model_pts - MAX_SHIFT_PTS, model_pts + MAX_SHIFT_PTS))
        return W_MODEL * model_pts + (1 - W_MODEL) * ratings_pts

    @classmethod
    def adjust(cls, st: MarketCalibration, home: str, away: str, margin: float, total: float,
               home_b2b: bool = False, away_b2b: bool = False) -> tuple[float, float]:
        """(margen, total) del local calibrados hacia el mercado."""
        if st.n_games == 0:
            return margin, total
        h, a = (total + margin) / 2, (total - margin) / 2
        hb, ab = float(home_b2b), float(away_b2b)
        h1 = cls._team_points(st, home, away, 1.0, h, a, hb, ab)
        a1 = cls._team_points(st, away, home, 0.0, a, h, ab, hb)
        return float(h1 - a1), float(h1 + a1)


W_CALIBRATED_VS_OPENING = 0.4  # elegido en tuning; 2026-27: MAE pts equipo 1.70 → 1.42


def mix_with_opening(margin: float, total: float, spread_open_home: float, total_open: float,
                     w_calibrated: float = W_CALIBRATED_VS_OPENING) -> tuple[float, float]:
    """Mezcla (margen, total) calibrados con la línea de apertura (spread del local: negativo =
    local favorito). Menor error vs cierre, pero la proyección deja de ser independiente."""
    open_margin = -spread_open_home
    return (w_calibrated * margin + (1 - w_calibrated) * open_margin,
            w_calibrated * total + (1 - w_calibrated) * total_open)


def back_to_back(games: pd.DataFrame, team: str, date: pd.Timestamp) -> bool:
    """El equipo jugó el día anterior a `date` (según el calendario `games`)."""
    prev = pd.Timestamp(date) - pd.Timedelta(days=1)
    g = games[pd.to_datetime(games["game_date"]) == prev]
    return bool(((g["home_team"] == team) | (g["away_team"] == team)).any())


def add_back_to_back(preds: pd.DataFrame, games: pd.DataFrame) -> pd.DataFrame:
    """Columnas home_b2b / away_b2b para cada predicción (local/visitante jugó el día anterior)."""
    g = games.assign(game_date=pd.to_datetime(games["game_date"]))
    played = set(zip(g["home_team"], g["game_date"])) | set(zip(g["away_team"], g["game_date"]))
    prev = pd.to_datetime(preds["game_date"]) - pd.Timedelta(days=1)
    return preds.assign(home_b2b=[(t, d) in played for t, d in zip(preds["home"], prev)],
                        away_b2b=[(t, d) in played for t, d in zip(preds["away"], prev)])
