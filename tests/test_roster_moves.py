"""Cambios de plantilla en temporada (traspasos/cortes) a partir de la plantilla actual de ESPN."""

from __future__ import annotations

import pandas as pd
import pytest

from nba_quant.features.availability import absence_impacts

REPL = (-1.0, 1.0)
RAPM = pd.DataFrame({"player_id": ["1", "2", "5", "6"], "o_rapm": [3.0, 0.0, 2.0, 1.0],
                     "d_rapm": [-1.0, 0.0, -2.0, 0.0], "poss_on": [5000.0] * 4})
UPCOMING = pd.DataFrame({"game_id": ["NEXT"], "game_date": [pd.Timestamp("2026-12-18")],
                         "home_team": ["DEN"], "away_team": ["ATL"], "season": [2027]})


def _box() -> pd.DataFrame:
    """10 partidos de DEN y 10 de LAC en la temporada 2027. Gordon (1) jugaba 30' con DEN;
    Hachimura (5) 28' y Dunn (6) 20' con LAC. Un partido de la temporada anterior pone a un
    jugador (7) en LAC para comprobar que no se mezclan temporadas."""
    rows = []
    for i in range(10):
        day = pd.Timestamp("2026-11-20") + pd.Timedelta(days=2 * i)
        rows += [
            {"game_id": f"D{i}", "game_date": day, "season": 2027, "team": "DEN", "player_id": "1",
             "player_name": "Aaron Gordon", "minutes": 30.0},
            {"game_id": f"D{i}", "game_date": day, "season": 2027, "team": "DEN", "player_id": "2",
             "player_name": "Stays Put", "minutes": 25.0},
            {"game_id": f"L{i}", "game_date": day, "season": 2027, "team": "LAC", "player_id": "5",
             "player_name": "Rui Hachimura", "minutes": 28.0},
            {"game_id": f"L{i}", "game_date": day, "season": 2027, "team": "LAC", "player_id": "6",
             "player_name": "Kris Dunn", "minutes": 20.0},
        ]
    rows.append({"game_id": "OLD", "game_date": pd.Timestamp("2026-04-10"), "season": 2026, "team": "LAC",
                 "player_id": "7", "player_name": "Offseason Signing", "minutes": 30.0})
    return pd.DataFrame(rows)


def _rosters() -> pd.DataFrame:
    """Después del traspaso: Gordon en LAC; Hachimura, Dunn y un fichaje de verano (7) en DEN."""
    return pd.DataFrame([
        {"team": "DEN", "player_id": "2", "player_name": "Stays Put"},
        {"team": "DEN", "player_id": "5", "player_name": "Rui Hachimura"},
        {"team": "DEN", "player_id": "6", "player_name": "Kris Dunn"},
        {"team": "DEN", "player_id": "7", "player_name": "Offseason Signing"},
        {"team": "LAC", "player_id": "1", "player_name": "Aaron Gordon"},
        {"team": "ATL", "player_id": "9", "player_name": "Hawk"},
    ])


def _injuries(*rows: tuple[str, str, str]) -> pd.DataFrame:
    cols = ["team", "player_name", "status", "detail"]
    return pd.DataFrame([{"team": t, "player_name": n, "status": s, "detail": ""} for t, n, s in rows], columns=cols)


def _den(teams: pd.DataFrame) -> pd.Series:
    return teams.set_index(["game_id", "team"]).loc[("NEXT", "DEN")]


def test_departed_player_counts_as_absence_for_old_team() -> None:
    rosters = _rosters()[lambda r: r["player_id"].isin(["2", "1", "9"])]  # sólo sale Gordon
    teams, players = absence_impacts(_injuries(), _box(), RAPM, UPCOMING, replacement=REPL, rosters=rosters)
    w = 30.0 / 48.0
    t = _den(teams)
    assert t["own_off_adj"] == pytest.approx(w * (REPL[0] - 3.0))
    assert t["opp_off_adj"] == pytest.approx(w * (REPL[1] - -1.0))
    row = players.set_index("player_id").loc["1"]
    assert row["p_out"] == 1.0 and "LAC" in row["status"]


def test_arrivals_add_value_to_new_team() -> None:
    teams, players = absence_impacts(_injuries(), _box(), RAPM, UPCOMING, replacement=REPL, rosters=_rosters())
    w_out, w5, w6 = 30.0 / 48.0, 28.0 / 48.0, 20.0 / 48.0
    t = _den(teams)
    expected_own = w_out * (REPL[0] - 3.0) + w5 * (2.0 - REPL[0]) + w6 * (1.0 - REPL[0])
    expected_opp = w_out * (REPL[1] - -1.0) + w5 * (-2.0 - REPL[1]) + w6 * (0.0 - REPL[1])
    assert t["own_off_adj"] == pytest.approx(expected_own)
    assert t["opp_off_adj"] == pytest.approx(expected_opp)
    arrived = players.set_index("player_id").loc["5"]
    assert arrived["p_out"] == 0.0 and "LAC" in arrived["status"]
    assert "7" not in set(players["player_id"])  # el fichaje de verano ya está en el prior de plantilla


def test_arrival_ruled_out_does_not_add_value() -> None:
    inj = _injuries(("DEN", "Rui Hachimura", "Out"), ("DEN", "Kris Dunn", "Out"))
    teams, players = absence_impacts(inj, _box(), RAPM, UPCOMING, replacement=REPL, rosters=_rosters())
    w = 30.0 / 48.0
    assert _den(teams)["own_off_adj"] == pytest.approx(w * (REPL[0] - 3.0))
    assert not {"5", "6"} & set(players["player_id"])


def test_without_rosters_behaviour_is_unchanged() -> None:
    teams, players = absence_impacts(_injuries(), _box(), RAPM, UPCOMING, replacement=REPL)
    assert teams.empty and players.empty


def test_team_missing_from_rosters_is_skipped() -> None:
    rosters = _rosters()[lambda r: r["team"] != "DEN"]
    teams, _ = absence_impacts(_injuries(), _box(), RAPM, UPCOMING, replacement=REPL, rosters=rosters)
    assert ("NEXT", "DEN") not in set(zip(teams["game_id"], teams["team"]))


def test_departed_player_also_on_injury_report_is_counted_once() -> None:
    rosters = _rosters()[lambda r: r["player_id"].isin(["2", "1", "9"])]
    inj = _injuries(("DEN", "Aaron Gordon", "Out"))
    teams, players = absence_impacts(inj, _box(), RAPM, UPCOMING, replacement=REPL, rosters=rosters)
    assert (players["player_id"] == "1").sum() == 1
    assert _den(teams)["own_off_adj"] == pytest.approx(30.0 / 48.0 * (REPL[0] - 3.0))
