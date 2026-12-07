"""Phase A: is the P(up) model calibrated on 1-minute price history?"""
from __future__ import annotations

from typing import Sequence

import pandas as pd

from .model import q_up, realized_move_per_minute


def build_samples(close: pd.Series, window: int = 15,
                  checkpoints: Sequence[int] = (3, 5, 8, 10, 12),
                  lookback: int = 60, vol_mult: float = 1.0) -> pd.DataFrame:
    """One row per (window, checkpoint).

    close: 1-minute closes indexed by a sorted timestamp index (UTC).
    A window starts when minute % window == 0; K is the close at that minute and
    the outcome is Up if the close `window` minutes later is >= K.
    Windows or look-backs that span a data gap (e.g. weekend) are skipped.
    """
    idx = close.index
    vals = close.to_numpy(dtype=float)
    one_min = pd.Timedelta(minutes=1)
    rows = []
    for i0 in (i for i, t in enumerate(idx) if t.minute % window == 0):
        end = i0 + window
        if i0 < lookback or end >= len(idx):
            continue
        if idx[end] - idx[i0] != window * one_min:
            continue
        strike, final = vals[i0], vals[end]
        for c in checkpoints:
            j = i0 + c
            if idx[j] - idx[j - lookback] != lookback * one_min:
                continue
            move = realized_move_per_minute(vals[j - lookback:j + 1])
            q = q_up(vals[j], strike, move, window - c, vol_mult)
            rows.append({"t0": idx[i0], "minute": c, "spot": vals[j], "strike": strike,
                         "q": q, "up": int(final >= strike)})
    return pd.DataFrame(rows)
