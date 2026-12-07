# 7. Greeks: how a binary's price moves

The "Greeks" measure how the contract price \(q\) changes when something else changes. For a binary they explain why the last few minutes are so violent.

Keep lesson 2's notation: \(q = \Phi(d)\), \(d = (S-K)/(s\sqrt{\tau})\), with \(s\) the typical one-minute move in dollars and \(\tau\) minutes left. \(\varphi\) is the height of the normal curve (\(\varphi(0) \approx 0.399\)).

For gold at $4,500 and 15% annual volatility, \(s \approx \$0.93\).

## Delta: sensitivity to the price

\[
\Delta = \frac{\partial q}{\partial S} = \frac{\varphi(d)}{s\sqrt{\tau}}
\]

Delta is largest at the strike (\(d = 0\)) and **grows as time runs out**:

| Minutes left | Typical move | Delta at the strike (cents per $1 of gold) |
|---|---|---|
| 15 | $3.61 | 11 |
| 5 | $2.08 | 19 |
| 1 | $0.93 | 43 |
| 0.25 | $0.47 | 86 |

With 15 seconds left and gold sitting on the strike, a $1 move swings the contract by 86 cents. That is why prices jump around near expiry, and why stale quotes there are both the biggest opportunity and the biggest risk.

Delta is also the **hedge ratio** from [lesson 5](05-stat-arb.md): to neutralise one contract's direction, hold \(\Delta\) ounces of gold short (for "Up").

## Gamma: how fast delta changes

\[
\Gamma = \frac{\partial^2 q}{\partial S^2} = -\frac{d\,\varphi(d)}{(s\sqrt{\tau})^2}
\]

- Gamma is **zero at the strike**, **negative when you are ahead** (\(d > 0\)) and **positive when you are behind**.
- In words: when you are ahead, each extra dollar of lead adds less and less (you are already near $1); when behind, a rally helps more and more.
- Near expiry \(\Gamma\) is huge, so a delta hedge needs constant re-sizing. Traders call this **pin risk**: when the price sits on the strike at expiry, the hedge can swing between "none" and "a lot" in seconds.

## Theta: the clock works for whoever is ahead

If the price stands still, the contract drifts toward $1 when ahead and toward $0 when behind:

\[
\frac{dq}{dt} = \frac{\varphi(d)\,d}{2\tau} \quad \text{per minute}
\]

**Example:** $1.50 ahead with 5 minutes left: \(d = 0.72\), \(q = 76.4\%\). If gold does not move for one minute, \(q\) rises by about \(\varphi(0.72) \times 0.72 / 10 \approx 2.2\) points (exact: 76.4% to 79.0%, +2.5).

A market that is slow to raise the price of a leading contract as time passes is leaving this theta on the table. That is the "same lead is worth more as time runs out" effect from lesson 2, written as a rate.

## Variance of the payoff

A contract worth \(q\) pays $1 or $0, so its payoff has variance \(q(1-q)\):

- Largest at \(q = 0.5\) (standard deviation $0.50 per share).
- Small near 0 or 1: a 95-cent contract has standard deviation about $0.22.

This is where the standard errors in [lesson 4](04-calibration.md) come from, and why results at prices near 50 cents are the noisiest.

## Exercise

Gold sits exactly on the strike with 2 minutes left (\(s = \$0.93\)). (a) Delta? (b) Gold then rises $0.50 instantly. New fair price of "Up"? (c) Is gamma positive or negative now?

??? success "Answer"
    (a) Typical move \(0.93 \times \sqrt{2} \approx \$1.32\); delta \(= 0.399 / 1.32 \approx 0.30\), i.e. 30 cents per dollar.
    (b) \(d = 0.50 / 1.32 \approx 0.38\), \(q = \Phi(0.38) \approx 64.8\%\). (Delta alone predicts 50 + 15 = 65; close because the move is small.)
    (c) Negative: you are now ahead, so further gains add less.

Code: `binopt.q_up` (compute deltas by bumping the spot by a cent)
