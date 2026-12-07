# 1. Price is probability, and EV is q minus p

You buy "Up" at price \(p\) (say $0.52). It pays $1 if right and $0 if wrong.

- Win: you make \(1 - p\) per share ($0.48).
- Lose: you lose \(p\) per share ($0.52).

If your true chance of winning is \(q\), the expected value (average profit per share) is

\[
EV = q(1-p) - (1-q)p = q - p
\]

With a fee \(f\) per share: \(EV = q - p - f\). **You profit only when your probability beats the price you pay.**

## Worked example

Price 0.52, fee 0.01, your \(q = 0.55\):

- \(EV = 0.55 - 0.52 - 0.01 = \$0.02\) per share
- $100 buys \(100 / 0.52 \approx 192\) shares, so expected profit is about $3.85 (3.8% of the stake)
- "Expected" is an average over many trades. Any single trade is a win or a loss.

## Exercise

Price 0.60, fee 0.01, \(q = 0.62\). (a) EV per share? (b) Break-even \(q\)?

??? success "Answer"
    (a) \(0.62 - 0.60 - 0.01 = \$0.01\). (b) Break-even \(q = p + f = 0.61\).

Code: `binopt.ev_per_share`
