# 2. Where q comes from

Over 15 minutes, drift is close to zero, so predicting direction from scratch is a coin flip. The useful question is:

> Given the price now (\(S\)), the price to beat (\(K\)), and the time left (\(\tau\) minutes), what is the chance the price finishes at or above \(K\)?

Treat price moves as random with a "typical move" that grows with the square root of time:

\[
q = \Phi(d), \qquad d = \frac{S - K}{\sigma_{\text{min}} \sqrt{\tau}}
\]

\(\Phi\) is the standard normal curve. \(d\) counts how many typical moves you are ahead.

| d | q |
|---|---|
| 0 | 50% |
| 1 | 84% |
| 2 | 98% |

## Worked example (gold)

Price to beat $4,500; gold at $4,501.50; 5 minutes left; annual volatility about 15%.

1. Per minute: \(15\% / \sqrt{525{,}600} \approx 0.0207\%\)
2. Over 5 minutes: \(0.0207\% \times \sqrt{5} \approx 0.0463\%\), i.e. about **$2.08**
3. \(d = 1.50 / 2.08 \approx 0.72\)
4. \(q = \Phi(0.72) \approx 76\%\)

Same $1.50 lead with 1 minute left: typical move about $0.93, \(d \approx 1.61\), \(q \approx 95\%\). **The same lead is worth more as time runs out.** That is where most mispricing lives.

## Estimating volatility (the hard part)

Use the standard deviation of the last 60-120 one-minute price changes, then scale by \(\sqrt{\tau}\). With a one-minute std of $0.85, five minutes gives $1.90 and \(q\) rises from 76% to about 79%.

Volatility changes through the day (London open, US open, data releases). A fixed number misprices those windows.

## Reading the market's implied volatility

Invert the formula: the market price \(p\) implies a typical move of \((S-K) / \Phi^{-1}(p)\). Lead $1.50 at price 0.70 implies $2.86, versus $2.08 from the model, so the market assumes about 21% annual vol against 15%. If your estimate is right, "Up" is cheap.

## Weak spots

- Real prices jump on news; the normal curve underestimates this. Cap \(q\) at about 0.95 and skip scheduled releases.
- Settlement is by the venue's oracle, not by your feed. Measure the difference.

Code: `binopt.q_up`, `binopt.realized_move_per_minute`, `binopt.implied_typical_move`
