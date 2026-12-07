# Learnings log

Newest first. One entry per session: what I learned, what I decided, what is still open.

## 2026-12-07: Kick-off

**Learned**

- A share's price is a probability; expected profit is `q - p - fee`. Break-even win rate is the price plus fees.
- `q = Phi((S-K) / (sigma * sqrt(tau)))`. The same lead is worth far more with 1 minute left than with 5.
- Kelly sizing is `(q - p) / (1 - p)`; use a quarter of it, because `q` is an estimate. About 1,000 trades are needed to confirm a 3-point edge.
- Calibration comes before edge. The model must be honest before it can beat the market.
- On a simulated random walk the model is calibrated (Brier about 0.161). Real gold is the test.

**Decided**

- Focus on gold 15-minute contracts first (I already have a 1-minute gold feed) rather than BTC, which looks more competitive.
- MkDocs Material for this site (Markdown only, maths support, no build tooling to learn).
- Paper trade with fills at the ask and exits at the bid.

**Open**

- Does Kalshi's demo list the contracts I want?
- How far back does Polymarket history go at 1-minute resolution?
- Current fee schedules.
- How different is the oracle price from my feed, window by window?
