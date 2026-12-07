"""Pricing maths for short-horizon binary ("Up or Down") contracts.

Notation (see docs/learn):
    p  price paid per share (0..1), q  your probability the share pays $1,
    S  current price, K  price to beat, tau  minutes left.
"""
from __future__ import annotations

import math
from statistics import NormalDist
from typing import Sequence

import numpy as np

_N = NormalDist()
# Calendar minutes. Crude for gold (trades ~23h x 5d): see docs/learn/04-calibration.md
MINUTES_PER_YEAR = 525_600


def annual_vol_to_move(price: float, annual_vol: float, minutes: float) -> float:
    """Typical price move (in price units) over `minutes` for an annualised vol."""
    return price * annual_vol * math.sqrt(minutes / MINUTES_PER_YEAR)


def realized_move_per_minute(prices: Sequence[float]) -> float:
    """Sample std dev of 1-minute price changes, from consecutive 1-minute prices."""
    diffs = np.diff(np.asarray(prices, dtype=float))
    if diffs.size < 2:
        raise ValueError("need at least 3 prices")
    return float(np.std(diffs, ddof=1))


def q_up(spot: float, strike: float, move_per_min: float, minutes_left: float,
         vol_mult: float = 1.0) -> float:
    """P(price at expiry >= strike) = Phi((S-K) / (sigma_per_min * sqrt(tau))).

    vol_mult > 1 widens the volatility (the usual fix for an overconfident model).
    """
    if minutes_left <= 0:
        return 1.0 if spot >= strike else 0.0
    typical = move_per_min * vol_mult * math.sqrt(minutes_left)
    if typical <= 0:
        return 1.0 if spot >= strike else 0.0
    return _N.cdf((spot - strike) / typical)


def implied_typical_move(spot: float, strike: float, price: float) -> float:
    """Typical move the market price implies: (S-K) / Phi^-1(p)."""
    z = _N.inv_cdf(price)
    ratio = (spot - strike) / z if z != 0 else float("nan")
    if not ratio > 0:
        raise ValueError("price is inconsistent with the direction of the lead (or lead is 0)")
    return ratio


def ev_per_share(q: float, price: float, fee: float = 0.0) -> float:
    """Expected profit per share: q - p - fee."""
    return q - price - fee


def kelly_fraction(q: float, price: float, fee: float = 0.0, scale: float = 0.25) -> float:
    """Fraction of bankroll to stake: scale * (q - p_eff) / (1 - p_eff). 0 if no edge."""
    p_eff = price + fee
    if q <= p_eff:
        return 0.0
    return scale * (q - p_eff) / (1.0 - p_eff)


def brier(qs: Sequence[float], outcomes: Sequence[int]) -> float:
    """Mean of (q - outcome)^2. Always saying 0.5 scores 0.25; lower is better."""
    q = np.asarray(qs, dtype=float)
    o = np.asarray(outcomes, dtype=float)
    return float(np.mean((q - o) ** 2))


def calibration_table(qs: Sequence[float], outcomes: Sequence[int], bins: int = 10):
    """Per probability bucket: count, mean predicted q, realised Up rate, std error."""
    q = np.asarray(qs, dtype=float)
    o = np.asarray(outcomes, dtype=float)
    edges = np.linspace(0.0, 1.0, bins + 1)
    idx = np.clip(np.digitize(q, edges) - 1, 0, bins - 1)
    rows = []
    for b in range(bins):
        m = idx == b
        n = int(m.sum())
        if n == 0:
            continue
        pred, real = float(q[m].mean()), float(o[m].mean())
        se = math.sqrt(max(pred * (1 - pred), 1e-12) / n)
        rows.append({"bucket": f"{edges[b]:.1f}-{edges[b + 1]:.1f}", "n": n,
                     "predicted": pred, "realised": real, "gap": real - pred,
                     "gap_in_se": (real - pred) / se})
    return rows
