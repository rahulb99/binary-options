# Plan: 12 hours, with a go / no-go at the end

Hands-on time is about 12 hours. Data collection runs on its own for 2-4 calendar weeks, so the clock time is longer than the work time.

| # | Block | Hours | Output |
|---|---|---|---|
| 0 | Setup: repo, Python environment, site live | 0.5 | Site builds, tests pass |
| 1 | Maths foundations: lessons 1-3 and exercises | 1.5 | Can compute EV, q and stake size by hand |
| 2 | Market mechanics: resolution rules, oracle, fees, tie rule | 1.0 | One-page rules sheet per venue |
| 3 | Build the P(up) model and volatility estimate on the gold feed | 2.0 | `q` for any moment in any window |
| 4 | Phase A calibration: does 75% mean 75%? | 1.5 | Calibration table, Brier score, tuned `vol_mult` |
| 5 | Phase B setup: record live prices, bid/ask and depth | 1.5 | Recorder running; spreads on file |
| 6 | Stat-arb scan: ladder breaks, Up+Down < $1, hedged-vol | 1.0 | Scanner output on recorded data |
| 7 | Phase C: paper trading and journaling | 2.0 | Paper log (target 500+ windows) |
| 8 | Review and go / no-go | 0.5 | Decision written in the journal |
| | **Total** | **11.5** | |

## Checklist

- [ ] 0. Repo published, Pages enabled, `pytest` green
- [ ] 1. Exercises in lessons 1-3 done without looking at the answers
- [ ] 2. Rules sheet: settlement source, start-price rule, tie rule, fees, trading hours
- [ ] 3. `build_samples` runs on 1-minute gold history
- [ ] 4. Calibration table written up in the journal
- [ ] 5. Recorder saves book levels and trades with aggressor side, per the [lesson 9 spec](learn/09-microstructure.md#recording-spec-updated)
- [ ] 6. Scanner flags gaps net of spread and fees
- [ ] 7. 500+ paper windows logged under the [protocol](journal/paper-trading.md)
- [ ] 8. Go / no-go decided

## Go / no-go (proposed, adjust before you start, not after)

**Go to small real money only if all hold:**

1. After tuning, calibration gaps are within about 2 standard errors in every bucket with 100+ samples.
2. Average paper edge, `q - ask - fee` with fills at the ask and exits at the bid, is positive over 500+ windows and more than 1.5 standard errors above zero.
3. The result survives splitting the data in half (tune on the first half, test on the second).
4. Settlement price vs my feed differs by less than my typical edge on at least 95% of windows.

If any fail: write up why, and stop. A clear "no" is a good outcome of this project.

## Assumptions still to verify

- Whether Kalshi's demo carries gold or BTC 15-minute contracts, and whether its order books resemble live ones.
- How far back Polymarket history goes at 1-minute resolution (see [mechanics](markets/mechanics.md)).
- Current fee schedules on each venue.
