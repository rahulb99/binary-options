# %% [markdown]
# # 01. Phase A: is the P(up) model calibrated on gold?
#
# Run cell by cell (VS Code "Run Cell", or `jupytext --to ipynb` to convert).
# Input: `data/gold_1m.csv` with columns `ts` (UTC timestamp) and `close`.
# Output: calibration table and Brier score. Tune `VOL_MULT`, re-run, and
# then check on a held-out second half.

# %%
import sys
sys.path.insert(0, "../src")

import pandas as pd
from binopt import brier, calibration_table
from binopt.backtest import build_samples

DATA = "../data/gold_1m.csv"
VOL_MULT = 1.0          # >1 widens volatility; the usual fix for overconfidence
CHECKPOINTS = (3, 5, 8, 10, 12)
LOOKBACK = 60           # one-minute changes used for volatility

# %%
df = pd.read_csv(DATA, parse_dates=["ts"]).sort_values("ts")
close = df.set_index("ts")["close"]
close.index = pd.DatetimeIndex(close.index).tz_localize("UTC") if close.index.tz is None else close.index
print(len(close), "bars", close.index.min(), "to", close.index.max())

# %%
half = len(close) // 2
for name, part in {"first half (tune)": close.iloc[:half], "second half (test)": close.iloc[half:]}.items():
    s = build_samples(part, checkpoints=CHECKPOINTS, lookback=LOOKBACK, vol_mult=VOL_MULT)
    print(f"\n{name}: {len(s)} samples, Brier {brier(s.q, s.up):.4f}  (random-walk benchmark about 0.161)")
    print(pd.DataFrame(calibration_table(s.q, s.up)).round(3).to_string(index=False))
