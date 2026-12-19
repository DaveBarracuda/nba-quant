"""Calibración de puntos por equipo hacia el mercado de cierre (point-in-time)."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from nba_quant.simulation import market_calibration as mc
from nba_quant.simulation.market_calibration import TeamPointsCalibrator


@pytest.fixture(autouse=True)
def _model_component_only(request, monkeypatch) -> None:
    """Los tests de recuperación miden la componente A (corrección del modelo); la mezcla con los
    ratings de mercado (B) tiene su propio test."""
    if "blend" not in request.node.name:
        monkeypatch.setattr(mc, "W_MODEL", 1.0)


TEAMS = ["AAA", "BBB", "CCC", "DDD", "EEE", "FFF"]
OFFENSE_BIAS = {"AAA": 4.0, "BBB": -3.0}  # el mercado ve a AAA anotar 4 más que el modelo, a BBB 3 menos


def _preds(n_days: int = 40, seed: int = 0) -> pd.DataFrame:
    """Partidos diarios entre pares de equipos; el mercado = modelo + sesgo de ataque por equipo."""
    rng = np.random.default_rng(seed)
    rows = []
    for day in range(n_days):
        order = rng.permutation(TEAMS)
        for i in range(0, len(order), 2):
            home, away = order[i], order[i + 1]
            h_model, a_model = 112 + rng.normal(0, 4), 110 + rng.normal(0, 4)
            h_mkt = h_model + OFFENSE_BIAS.get(home, 0.0)
            a_mkt = a_model + OFFENSE_BIAS.get(away, 0.0)
            rows.append({"game_date": pd.Timestamp("2026-11-01") + pd.Timedelta(days=day), "home": home, "away": away,
                         "exp_margin": h_model - a_model, "exp_total": h_model + a_model,
                         "market_spread": -(h_mkt - a_mkt), "market_total": h_mkt + a_mkt})
    return pd.DataFrame(rows)


def test_recovers_team_offense_bias() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-12-20"))
    m, t = cal.adjust(st, "AAA", "BBB", 2.0, 222.0)
    # puntos modelo: AAA 112, BBB 110 -> mercado esperado AAA 116, BBB 107
    assert m == pytest.approx(9.0, abs=0.6)
    assert t == pytest.approx(223.0, abs=0.6)


def test_neutral_teams_barely_move() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-12-20"))
    m, t = cal.adjust(st, "CCC", "DDD", 3.0, 220.0)
    assert m == pytest.approx(3.0, abs=0.6)
    assert t == pytest.approx(220.0, abs=0.6)


def test_state_is_point_in_time() -> None:
    p = _preds()
    late = p["game_date"] >= pd.Timestamp("2026-11-21")
    p.loc[late, "market_total"] += 40.0  # un cambio futuro no puede filtrarse a fechas anteriores
    cal = TeamPointsCalibrator(p)
    st = cal.state(pd.Timestamp("2026-11-21"))
    _, t = cal.adjust(st, "CCC", "DDD", 0.0, 220.0)
    assert t == pytest.approx(220.0, abs=0.6)


def test_without_history_is_identity() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-10-01"))
    assert st.n_games == 0
    assert cal.adjust(st, "AAA", "BBB", 2.0, 222.0) == (2.0, 222.0)


def test_unknown_team_gets_only_global_correction() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-12-20"))
    m, t = cal.adjust(st, "ZZZ", "CCC", 1.0, 221.0)
    assert m == pytest.approx(1.0, abs=0.8)
    assert t == pytest.approx(221.0, abs=0.8)


def test_projection_applies_market_calibration(cfg, pipeline_run, league) -> None:
    from nba_quant.simulation.slate import SlateSimulator

    pipe, feats = pipeline_run
    sim = SlateSimulator(cfg, feats, pipe.games, league.odds, league.officials)
    bt = sim.backtest(min_games_played=4, n_sims=500)
    sim.fit_calibrator(bt)
    gid = league.games.sort_values("game_date")["game_id"].iloc[-1]
    row = sim.project_game(gid, with_props=False).row
    assert {"calib_shift_margin", "calib_shift_total", "calib_n_games"} <= set(row)
    assert row["calib_n_games"] > 0
    assert row["exp_margin"] == pytest.approx(row["model_margin_raw"] + row["calib_shift_margin"], abs=0.3)
    assert row["exp_total"] == pytest.approx(row["model_total_raw"] + row["calib_shift_total"], abs=0.3)
    assert row["calib_used_opening"] is False

    sim.calibration_with_opening = True
    odds = league.odds[league.odds["game_id"] == gid].iloc[0]
    row2 = sim.project_game(gid, with_props=False).row
    assert row2["calib_used_opening"] is True
    exp_t = 0.4 * row["exp_total"] + 0.6 * float(odds["total_open"])
    assert row2["exp_total"] == pytest.approx(exp_t, abs=0.5)


def test_fit_calibrator_runs_its_own_recent_backtest(cfg, pipeline_run, league) -> None:
    from nba_quant.simulation.slate import SlateSimulator

    pipe, feats = pipeline_run
    sim = SlateSimulator(cfg, feats, pipe.games, league.odds, league.officials)
    cal = sim.fit_calibrator(min_games_played=4)
    assert len(cal.rows) > 0
    assert cal.state().n_games == len(cal.rows) // 2


def test_learns_back_to_back_penalty() -> None:
    p = _preds()
    rng = np.random.default_rng(1)
    p["home_b2b"] = rng.random(len(p)) < 0.3
    p["away_b2b"] = False
    # el mercado le quita 2 pts al local que jugó ayer
    p["market_spread"] += 2.0 * p["home_b2b"]
    p["market_total"] -= 2.0 * p["home_b2b"]
    cal = TeamPointsCalibrator(p)
    st = cal.state(pd.Timestamp("2026-12-20"))
    rested = cal.adjust(st, "CCC", "DDD", 3.0, 220.0)
    tired = cal.adjust(st, "CCC", "DDD", 3.0, 220.0, home_b2b=True)
    assert rested[0] - tired[0] == pytest.approx(2.0, abs=0.5)
    assert rested[1] - tired[1] == pytest.approx(2.0, abs=0.5)


def test_huber_resists_a_corrupt_line() -> None:
    p = _preds()
    p.loc[len(p) - 1, "market_total"] += 60.0  # línea corrupta en el último partido
    cal = TeamPointsCalibrator(p)
    st = cal.state(pd.Timestamp("2026-12-20"))
    _, t = cal.adjust(st, "CCC", "DDD", 0.0, 220.0)
    assert t == pytest.approx(220.0, abs=1.0)


def test_add_back_to_back_flags_teams_that_played_yesterday() -> None:
    from nba_quant.simulation.market_calibration import add_back_to_back, back_to_back

    games = pd.DataFrame({"game_date": pd.to_datetime(["2026-12-01", "2026-12-01"]),
                          "home_team": ["AAA", "CCC"], "away_team": ["BBB", "DDD"]})
    preds = pd.DataFrame({"game_date": pd.to_datetime(["2026-12-02"]), "home": ["BBB"], "away": ["EEE"]})
    out = add_back_to_back(preds, games)
    assert bool(out.loc[0, "home_b2b"]) and not bool(out.loc[0, "away_b2b"])
    assert back_to_back(games, "AAA", pd.Timestamp("2026-12-02"))
    assert not back_to_back(games, "AAA", pd.Timestamp("2026-12-03"))


def test_blend_mixes_model_correction_and_market_ratings() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-12-20"))
    a = mc._component(st.model, "AAA", "BBB", 1.0, 112.0, 110.0, 0.0, 0.0) + 112.0
    b = mc._component(st.ratings, "AAA", "BBB", 1.0, 0.0, 0.0, 0.0, 0.0)
    expected = mc.W_MODEL * a + (1 - mc.W_MODEL) * b
    assert TeamPointsCalibrator._team_points(st, "AAA", "BBB", 1.0, 112.0, 110.0, 0.0, 0.0) == pytest.approx(expected)
    assert st.ratings.n_games == st.model.n_games > 0


def test_blend_skips_ratings_for_unknown_team() -> None:
    cal = TeamPointsCalibrator(_preds())
    st = cal.state(pd.Timestamp("2026-12-20"))
    only_model = mc._component(st.model, "ZZZ", "CCC", 0.0, 110.0, 111.0, 0.0, 0.0) + 110.0
    assert TeamPointsCalibrator._team_points(st, "ZZZ", "CCC", 0.0, 110.0, 111.0, 0.0, 0.0) == pytest.approx(only_model)


def test_mix_with_opening_weights_calibrated_and_opening_line() -> None:
    m, t = mc.mix_with_opening(6.0, 230.0, spread_open_home=-2.0, total_open=220.0, w_calibrated=0.4)
    assert m == pytest.approx(0.4 * 6.0 + 0.6 * 2.0)
    assert t == pytest.approx(0.4 * 230.0 + 0.6 * 220.0)


def test_rows_without_market_are_ignored() -> None:
    p = _preds()
    p.loc[::3, ["market_spread", "market_total"]] = np.nan
    cal = TeamPointsCalibrator(p)
    st = cal.state(pd.Timestamp("2026-12-20"))
    m, _ = cal.adjust(st, "AAA", "BBB", 2.0, 222.0)
    assert m == pytest.approx(9.0, abs=0.8)
