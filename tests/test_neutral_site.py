"""Cancha neutral: sin ventaja de local en proyección, calibrador de sesgos ni Kalman."""

from __future__ import annotations

import numpy as np
import pytest

from nba_quant.config import DEFAULT_CONFIG
from nba_quant.models.kalman import TeamStrengthKalman
from nba_quant.simulation.bias import game_table
from nba_quant.simulation.slate import SlateSimulator


def _mark_neutral(games, game_id):
    g = games.copy()
    g["neutral_site"] = g["game_id"] == game_id
    return g


def test_game_context_drops_home_court_on_neutral_site(cfg, pipeline_run, league) -> None:
    pipe, feats = pipeline_run
    ordered = league.games.sort_values("game_date")["game_id"]
    neutral_gid, home_gid = ordered.iloc[-1], ordered.iloc[-2]
    sim = SlateSimulator(cfg, feats, _mark_neutral(pipe.games, neutral_gid), league.odds)
    assert sim.game_context(neutral_gid).hca == 0.0
    assert sim.game_context(home_gid).hca != 0.0


def test_neutral_site_shrinks_projected_home_margin(cfg, pipeline_run, league) -> None:
    pipe, feats = pipeline_run
    gid = league.games.sort_values("game_date")["game_id"].iloc[-1]
    base = SlateSimulator(cfg, feats, pipe.games, league.odds).project_game(gid, with_props=False)
    neutral = SlateSimulator(cfg, feats, _mark_neutral(pipe.games, gid), league.odds).project_game(gid, with_props=False)
    assert neutral.row["exp_margin"] < base.row["exp_margin"] - 0.5


def test_bias_table_excludes_neutral_games_from_home_court(pipeline_run) -> None:
    pipe, feats = pipeline_run
    feats = feats.reset_index() if "team" not in feats.columns else feats
    played = feats[feats["target_margin"].notna()]["game_id"].unique()
    gid = played[0]
    full = game_table(feats, pipe.games)
    without = game_table(feats, _mark_neutral(pipe.games, gid))
    assert gid in full.index
    assert gid not in without.index
    assert len(without) == len(full) - 1


def test_kalman_missing_neutral_flag_is_not_neutral() -> None:
    from nba_quant.models.kalman import _is_true

    assert _is_true(True) and not _is_true(False)
    assert not _is_true(float("nan")) and not _is_true(None)


def test_kalman_neutral_game_is_symmetric() -> None:
    def run(neutral: bool) -> tuple[float, float]:
        kf = TeamStrengthKalman(DEFAULT_CONFIG.kalman, DEFAULT_CONFIG.decay)
        kf.update_game("AAA", "BBB", 110, 110, 100, 100, neutral=neutral)
        return float(kf.states["AAA"].mean[0]), float(kf.states["BBB"].mean[0])

    home_off, away_off = run(neutral=True)
    assert home_off == pytest.approx(away_off)
    home_off, away_off = run(neutral=False)
    assert not np.isclose(home_off, away_off)
