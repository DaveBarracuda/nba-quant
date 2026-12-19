"""Ajuste por bajas del día (reporte de lesiones de ESPN) en pts/100.

Para cada jugador del reporte que juega para un equipo con partido próximo:

    w        = P(baja) · presencia · mpg / 48         (fracción de un puesto en pista)
    Δataque  = w · (RAPM_o reemplazo − RAPM_o jugador)   -> ataque de su equipo
    Δrival   = w · (RAPM_d reemplazo − RAPM_d jugador)   -> ataque del rival (d > 0 = permite más)

- P(baja): `Out` = 1; `Day-To-Day` según el texto (doubtful / questionable / probable).
- presencia = partidos jugados en los últimos 10 de su equipo / 10. Un jugador que ya no venía
  jugando ya está reflejado en el rating del equipo, así que su baja casi no mueve la proyección.
- mpg = minutos medios en esos partidos jugados.
- El reemplazo es el nivel bajo de la rotación (mismo criterio que el prior de plantilla).
El reporte es una foto de hoy: sólo se aplica a partidos futuros, nunca al backtest.
"""

from __future__ import annotations

import re
import unicodedata

import pandas as pd

from nba_quant.features.roster import REPLACEMENT_QUANTILE, compute_rapm
from nba_quant.logging_utils import get_logger

log = get_logger("availability")

RECENT_GAMES = 10
MINUTES_PER_GAME = 48.0
MIN_RAPM_POSS = 1500.0  # posesiones en pista para entrar en la rotación que define el reemplazo
MAX_TEAM_ADJ = 8.0  # pts/100: tope del ajuste total de un equipo
DTD_DEFAULT = 0.4
DTD_KEYWORDS = (("doubtful", 0.75), ("questionable", 0.5), ("probable", 0.1))
SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "v"}
TEAM_COLUMNS = ["game_id", "team", "own_off_adj", "opp_off_adj", "n_players"]


def absence_probability(status: object, detail: object) -> float:
    """Probabilidad de que el jugador no juegue según el estado y el comentario de ESPN."""
    s = str(status or "").strip().lower()
    if s == "out":
        return 1.0
    if s not in ("day-to-day", "doubtful", "questionable"):
        return 0.0
    text = f"{s} {detail or ''}".lower()
    for word, p in DTD_KEYWORDS:
        if word in text:
            return p
    return DTD_DEFAULT


def normalize_name(name: object) -> str:
    """Nombre comparable: sin acentos, puntuación ni sufijos (Jr., III...)."""
    s = unicodedata.normalize("NFKD", str(name or "")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z ]", "", s.replace("-", " "))
    return " ".join(w for w in s.split() if w not in SUFFIXES)


def replacement_level(rapm: pd.DataFrame) -> tuple[float, float]:
    """(RAPM_o, RAPM_d) de reemplazo: percentil bajo del ataque y alto de la defensa permitida."""
    rot = rapm[rapm["poss_on"] >= MIN_RAPM_POSS]
    if rot.empty:
        return 0.0, 0.0
    return float(rot["o_rapm"].quantile(REPLACEMENT_QUANTILE)), float(rot["d_rapm"].quantile(1 - REPLACEMENT_QUANTILE))


def _recent_usage(box: pd.DataFrame, team: str, before: pd.Timestamp) -> pd.DataFrame:
    """Por jugador del equipo: presencia y mpg en sus últimos RECENT_GAMES partidos antes de `before`."""
    b = box[(box["team"] == team) & (box["game_date"] < before)]
    if b.empty:
        return pd.DataFrame(columns=["player_id", "player_name", "key", "presence", "mpg"])
    last = b.sort_values("game_date")["game_id"].drop_duplicates().tail(RECENT_GAMES)
    played = b[b["game_id"].isin(last) & (b["minutes"].fillna(0) > 0)]
    usage = played.groupby("player_id").agg(games=("game_id", "nunique"), mpg=("minutes", "mean"))
    names = b.sort_values("game_date").groupby("player_id")["player_name"].last()
    out = pd.DataFrame({"player_name": names}).join(usage).reset_index()
    out["presence"] = out["games"].fillna(0) / len(last)
    out["mpg"] = out["mpg"].fillna(0.0)
    out["key"] = out["player_name"].map(normalize_name)
    return out.drop(columns="games")


def _team_rows(inj: pd.DataFrame, usage: pd.DataFrame, rapm: pd.DataFrame, repl: tuple[float, float],
               game_id: str, team: str) -> list[dict]:
    rows = []
    by_key = usage.drop_duplicates("key", keep="last").set_index("key")
    for _, i in inj.iterrows():
        key = normalize_name(i["player_name"])
        if key not in by_key.index:
            continue
        u = by_key.loc[key]
        p_out = absence_probability(i.get("status"), i.get("detail"))
        known = u["player_id"] in rapm.index
        o = float(rapm.at[u["player_id"], "o_rapm"]) if known else repl[0]
        d = float(rapm.at[u["player_id"], "d_rapm"]) if known else repl[1]
        w = p_out * float(u["presence"]) * float(u["mpg"]) / MINUTES_PER_GAME
        rows.append({"game_id": game_id, "team": team, "player_id": str(u["player_id"]),
                     "player_name": u["player_name"], "status": i.get("status"), "p_out": p_out,
                     "presence": float(u["presence"]), "mpg": float(u["mpg"]), "o_rapm": o, "d_rapm": d,
                     "own_off_adj": w * (repl[0] - o), "opp_off_adj": w * (repl[1] - d)})
    return rows


def _rapm_values(rapm: pd.DataFrame, player_id: str, repl: tuple[float, float]) -> tuple[float, float]:
    if player_id in rapm.index:
        return float(rapm.at[player_id, "o_rapm"]), float(rapm.at[player_id, "d_rapm"])
    return repl


def _season_box(box: pd.DataFrame, game: object) -> pd.DataFrame:
    """Partidos de la temporada del partido: los cambios del verano ya están en el prior de plantilla."""
    season = getattr(game, "season", None)
    if "season" not in box.columns or season is None or pd.isna(season):
        return box
    return box[box["season"] == season]


def _departed_rows(usage: pd.DataFrame, on_roster: set[str], new_team: dict[str, str], rapm: pd.DataFrame,
                   repl: tuple[float, float], game_id: str, team: str) -> list[dict]:
    """Jugadores de la rotación reciente que ya no están en la plantilla: baja segura (P = 1)."""
    gone = usage[~usage["player_id"].isin(on_roster) & (usage["presence"] > 0) & (usage["mpg"] > 0)]
    rows = []
    for u in gone.itertuples(index=False):
        o, d = _rapm_values(rapm, u.player_id, repl)
        w = float(u.presence) * float(u.mpg) / MINUTES_PER_GAME
        dest = new_team.get(u.player_id)
        rows.append({"game_id": game_id, "team": team, "player_id": u.player_id, "player_name": u.player_name,
                     "status": f"Traspaso a {dest}" if dest else "Fuera de plantilla", "p_out": 1.0,
                     "presence": float(u.presence), "mpg": float(u.mpg), "o_rapm": o, "d_rapm": d,
                     "own_off_adj": w * (repl[0] - o), "opp_off_adj": w * (repl[1] - d)})
    return rows


def _injury_p_out(injuries: pd.DataFrame | None, team: str) -> dict[str, float]:
    """nombre normalizado -> P(baja) del reporte de hoy para un equipo."""
    if injuries is None or injuries.empty:
        return {}
    inj = injuries[injuries["team"] == team]
    details = inj["detail"] if "detail" in inj.columns else pd.Series([""] * len(inj), index=inj.index)
    return {normalize_name(n): absence_probability(s, d) for n, s, d in zip(inj["player_name"], inj["status"], details)}


def _arrival_rows(roster: pd.DataFrame, usage: pd.DataFrame, box: pd.DataFrame, injuries: pd.DataFrame | None,
                  rapm: pd.DataFrame, repl: tuple[float, float], game_id: str, team: str,
                  before: pd.Timestamp) -> list[dict]:
    """Jugadores de la plantilla que en esta temporada jugaban con otro equipo: suman su valor
    sobre el reemplazo, con el uso que tenían allí y descontando su P(baja) del reporte de hoy."""
    newcomers = roster[~roster["player_id"].isin(set(usage.loc[usage["presence"] > 0, "player_id"]))]
    p_out_by_key = _injury_p_out(injuries, team)
    rows = []
    for pid, name in zip(newcomers["player_id"], newcomers["player_name"]):
        played = box[(box["player_id"] == pid) & (box["game_date"] < before) & (box["minutes"].fillna(0) > 0)]
        if played.empty:
            continue
        prev = str(played.sort_values("game_date")["team"].iloc[-1])
        if prev == team:
            continue
        prev_usage = _recent_usage(box, prev, before).set_index("player_id")
        if pid not in prev_usage.index or prev_usage.at[pid, "presence"] <= 0:
            continue
        u = prev_usage.loc[pid]
        w = (1.0 - p_out_by_key.get(normalize_name(name), 0.0)) * float(u["presence"]) * float(u["mpg"]) / MINUTES_PER_GAME
        if w <= 0:
            continue
        o, d = _rapm_values(rapm, pid, repl)
        rows.append({"game_id": game_id, "team": team, "player_id": pid, "player_name": name,
                     "status": f"Llega de {prev}", "p_out": 0.0, "presence": float(u["presence"]),
                     "mpg": float(u["mpg"]), "o_rapm": o, "d_rapm": d,
                     "own_off_adj": w * (o - repl[0]), "opp_off_adj": w * (d - repl[1])})
    return rows


def _roster_move_rows(rosters: pd.DataFrame, injuries: pd.DataFrame | None, box: pd.DataFrame,
                      rapm: pd.DataFrame, repl: tuple[float, float], upcoming: pd.DataFrame) -> list[dict]:
    """Traspasos y cortes en temporada según la plantilla actual de ESPN (foto de hoy)."""
    rosters = rosters.assign(player_id=rosters["player_id"].astype(str))
    new_team = dict(zip(rosters["player_id"], rosters["team"]))
    rows = []
    for g in upcoming.itertuples(index=False):
        sbox = _season_box(box, g)
        before = pd.Timestamp(g.game_date)
        for team in (g.home_team, g.away_team):
            roster = rosters[rosters["team"] == team]
            if roster.empty:  # sin plantilla (falló la descarga): no se puede saber quién salió
                continue
            usage = _recent_usage(sbox, team, before)
            rows += _departed_rows(usage, set(roster["player_id"]), new_team, rapm, repl, g.game_id, team)
            rows += _arrival_rows(roster, usage, sbox, injuries, rapm, repl, g.game_id, team, before)
    return rows


def _injury_rows(injuries: pd.DataFrame, box: pd.DataFrame, rapm: pd.DataFrame, repl: tuple[float, float],
                 upcoming: pd.DataFrame) -> list[dict]:
    rows = []
    for g in upcoming.itertuples(index=False):
        for team in (g.home_team, g.away_team):
            inj = injuries[injuries["team"] == team]
            if not inj.empty:
                rows += _team_rows(inj, _recent_usage(box, team, pd.Timestamp(g.game_date)), rapm, repl, g.game_id, team)
    return rows


def absence_impacts(injuries: pd.DataFrame | None, box: pd.DataFrame, rapm: pd.DataFrame, upcoming: pd.DataFrame,
                    replacement: tuple[float, float] | None = None,
                    rosters: pd.DataFrame | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(por equipo-partido, por jugador). `box` necesita game_id, game_date, team, player_id,
    player_name, minutes (y season para los traspasos); `rapm` player_id, o_rapm, d_rapm, poss_on;
    `upcoming` game_id, game_date, home_team, away_team; `rosters` (opcional, plantilla actual)
    team, player_id, player_name. Ajustes en pts/100 sobre el ataque de cada equipo."""
    empty = pd.DataFrame(columns=TEAM_COLUMNS), pd.DataFrame()
    has_inj = injuries is not None and not injuries.empty
    has_rosters = rosters is not None and not rosters.empty
    if not (has_inj or has_rosters) or box.empty or upcoming.empty:
        return empty
    repl = replacement if replacement is not None else replacement_level(rapm)
    rapm_idx = rapm.assign(player_id=rapm["player_id"].astype(str)).drop_duplicates("player_id").set_index("player_id")
    box = box.assign(player_id=box["player_id"].astype(str), game_date=pd.to_datetime(box["game_date"]))
    players = _roster_move_rows(rosters, injuries, box, rapm_idx, repl, upcoming) if has_rosters else []
    if has_inj:
        players += _injury_rows(injuries, box, rapm_idx, repl, upcoming)
    if not players:
        return empty
    # un traspasado que además siga en el reporte de su exequipo cuenta una sola vez
    p = pd.DataFrame(players).drop_duplicates(["game_id", "team", "player_id"], keep="first")
    teams = (p.groupby(["game_id", "team"])
             .agg(own_off_adj=("own_off_adj", "sum"), opp_off_adj=("opp_off_adj", "sum"),
                  n_players=("player_id", "size")).reset_index())
    teams[["own_off_adj", "opp_off_adj"]] = teams[["own_off_adj", "opp_off_adj"]].clip(-MAX_TEAM_ADJ, MAX_TEAM_ADJ)
    log.info("Bajas y traspasos: %d jugadores valorados en %d equipos (reemplazo o=%.2f d=%.2f)",
             len(p), len(teams), *repl)
    return teams, p.sort_values("own_off_adj").reset_index(drop=True)


def build_absences(injuries: pd.DataFrame | None, poss: pd.DataFrame | None, player_box: pd.DataFrame,
                   games: pd.DataFrame, upcoming: pd.DataFrame,
                   rosters: pd.DataFrame | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Bajas y traspasos de los partidos de `upcoming` con RAPM de la temporada actual y la anterior."""
    no_inputs = (injuries is None or injuries.empty) and (rosters is None or rosters.empty)
    if no_inputs or upcoming.empty or player_box is None or player_box.empty:
        return pd.DataFrame(columns=TEAM_COLUMNS), pd.DataFrame()
    season = int(upcoming["season"].max()) if "season" in upcoming.columns else int(games["season"].max())
    recent_ids = games.loc[games["season"].isin([season - 1, season]), "game_id"]
    rapm = (compute_rapm(poss[poss["game_id"].isin(recent_ids)]) if poss is not None and not poss.empty
            else pd.DataFrame(columns=["player_id", "o_rapm", "d_rapm", "poss_on"]))
    box = player_box.drop(columns=["game_date", "season"], errors="ignore").merge(
        games[["game_id", "game_date", "season"]].drop_duplicates("game_id"), on="game_id")
    return absence_impacts(injuries, box, rapm, upcoming, rosters=rosters)
