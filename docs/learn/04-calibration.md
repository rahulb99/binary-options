# 4. Calibration: does 75% mean 75%?

A model is **calibrated** if, among all moments where it said about 75%, "Up" happened about 75% of the time.

## How to test

1. Record the model's \(q\) at many moments (`binopt.backtest.build_samples`).
2. Group by \(q\) (10 buckets). In each bucket compare the predicted rate with the realised rate.
3. Gap in standard errors = \((\text{realised} - \text{predicted}) / \sqrt{p(1-p)/n}\). Beyond about 2 means a real problem.
4. **Brier score** = average of \((q - \text{outcome})^2\) with outcome 1 for Up, 0 for Down. Always saying 50% scores 0.25; lower is better.

## Worked example

On 200 moments where the model said 75%, Up won 138 times: 69% realised, gap 6 points. One standard error is \(\sqrt{0.75 \times 0.25 / 200} \approx 3.1\) points, so the gap is about 2 standard errors: **overconfident**. Fix by widening volatility (`vol_mult` 1.1-1.2) or pulling \(q\) toward 50%, then re-test on data you did not tune on.

## Benchmark: what "good" looks like

On a simulated Gaussian random walk (40 days of 1-minute bars, same pipeline, see `tests/test_model.py`), a correct model scores:

| Quantity | Value |
|---|---|
| Samples | about 19,000 |
| Brier score | about 0.161 |
| Largest bucket gap | under 2 standard errors |

Real gold will score worse: fat tails, changing volatility and oracle differences all hurt. The size of the shortfall is the first thing to measure.

## Two traps when reading the table

!!! warning "Noise is bigger than it looks"
    1. **Ten buckets, so some will look off by chance.** Even on a perfect simulated random walk, one or two buckets land beyond 2 standard errors. Look for a pattern (for example, every high bucket overconfident), not a single bad cell.
    2. **Checkpoints within one window are not independent.** All five checkpoints in a window share the same outcome, so the real sample size is closer to the number of windows than the number of rows, and the standard errors above are too small. For a cleaner test, use one checkpoint per window, or treat the standard errors as optimistic.

## Calibration is not edge

A calibrated model only says your probabilities are honest. Edge needs \(q\) to beat the **market price** after spread and fees, so also compare your Brier score against the market price's own Brier score.

## Known simplifications

- `MINUTES_PER_YEAR` uses calendar minutes. Gold trades about 23 hours a day, 5 days a week. For per-minute volatility estimated from recent data this matters little, but it does for the fixed annual-vol shortcut.
- Windows spanning data gaps (weekends) are skipped.

Code: `binopt.calibration_table`, `binopt.brier`, `binopt.backtest.build_samples`
