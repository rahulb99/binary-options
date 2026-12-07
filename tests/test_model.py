"""Checks the worked examples used in docs/learn, then sanity-tests calibration."""
import numpy as np
import pandas as pd
import pytest

from binopt import (annual_vol_to_move, brier, calibration_table, ev_per_share,
                    implied_typical_move, kelly_fraction, q_up)
from binopt.backtest import build_samples


def test_step1_ev_examples():
    assert ev_per_share(0.55, 0.52, 0.01) == pytest.approx(0.02)
    assert ev_per_share(0.62, 0.60, 0.01) == pytest.approx(0.01)


def test_step2_gold_example():
    move = annual_vol_to_move(4500, 0.15, 5)
    assert move == pytest.approx(2.08, abs=0.01)
    assert q_up(4501.5, 4500, move / 5 ** 0.5, 5) == pytest.approx(0.764, abs=0.002)
    # same lead, 1 minute left -> ~95%
    assert q_up(4501.5, 4500, 0.93, 1) == pytest.approx(0.946, abs=0.002)
    assert q_up(4500, 4500, 0.93, 7) == pytest.approx(0.5)


def test_implied_move():
    assert implied_typical_move(4501.5, 4500, 0.70) == pytest.approx(2.86, abs=0.01)
    with pytest.raises(ValueError):
        implied_typical_move(4499, 4500, 0.70)


def test_kelly():
    assert kelly_fraction(0.76, 0.70, scale=1.0) == pytest.approx(0.20)
    assert kelly_fraction(0.85, 0.80, scale=0.25) == pytest.approx(0.0625)
    assert kelly_fraction(0.60, 0.61) == 0.0


def test_brier_coin_flip():
    assert brier([0.5] * 10, [1, 0] * 5) == pytest.approx(0.25)


def test_model_is_roughly_calibrated_on_a_random_walk():
    """If prices really are a Gaussian random walk, the model should be calibrated.
    This validates the pipeline; real gold will be worse (fat tails, vol changes)."""
    rng = np.random.default_rng(7)
    n = 60 * 24 * 40  # 40 days of 1-minute bars
    idx = pd.date_range("2026-01-01", periods=n, freq="min", tz="UTC")
    close = pd.Series(4500 + np.cumsum(rng.normal(0, 0.9, n)), index=idx)
    s = build_samples(close)
    assert len(s) > 10_000
    assert brier(s.q, s.up) < 0.20
    rows = [r for r in calibration_table(s.q, s.up) if r["n"] >= 500]
    assert rows and all(abs(r["gap"]) < 0.04 for r in rows)
