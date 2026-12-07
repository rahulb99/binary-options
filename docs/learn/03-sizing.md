# 3. Sizing (Kelly)

A real edge can still ruin you if the bets are too big. The Kelly stake maximises long-run growth:

\[
f^* = \frac{q - p}{1 - p}
\]

Edge divided by your profit per share.

## Worked example

\(p = 0.70\), \(q = 0.76\): \(f^* = 0.06 / 0.30 = 20\%\) of bankroll. Far too aggressive, because \(q\) is an estimate. If the true \(q\) is 0.72, the edge is two-thirds smaller.

Use a fraction of Kelly, usually 1/4 to 1/2. Quarter Kelly here is **5%**. Include the fee by using \(p + f\) in place of \(p\).

## How sure can you be of an edge?

The win rate after \(n\) trades is accurate to about \(\pm\sqrt{0.25/n}\) (one standard error):

| Trades | Std error |
|---|---|
| 100 | about 5 points |
| 1,000 | about 1.6 points |

A real 3-point edge needs roughly 1,000 trades to confirm. Do not size up after a hot streak.

## Exercise

Price 0.80, \(q = 0.85\), bankroll $1,000, quarter Kelly. Stake?

??? success "Answer"
    \(f^* = 0.05 / 0.20 = 25\%\); quarter Kelly is 6.25%, so **$62.50**.

Code: `binopt.kelly_fraction`
