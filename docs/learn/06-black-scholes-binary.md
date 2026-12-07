# 6. Binary options in the Black-Scholes world

Lesson 2 gave a quick formula for \(q\). This lesson shows where it comes from, why it is the same formula option traders use, and why over 15 minutes "price" and "probability" are nearly the same thing.

## The textbook price of a binary

A **cash-or-nothing call** pays $1 if the price at expiry \(S_T\) is at or above the strike \(K\), and nothing otherwise. Under the Black-Scholes model (prices move as a log-normal random walk with volatility \(\sigma\)), its fair price is

\[
\text{price} = e^{-rT}\,\Phi(d_2), \qquad
d_2 = \frac{\ln(S/K) + (r - \tfrac12\sigma^2)\,T}{\sigma\sqrt{T}}
\]

with \(T\) in years and \(r\) the interest rate.

### Why lesson 2's formula is the same thing

Over 15 minutes three simplifications are almost exact:

1. \(e^{-rT} \approx 1\): 15 minutes of interest is nothing.
2. \(\tfrac12\sigma^2 T \approx 0\): at 15% volatility over 5 minutes it is about \(10^{-7}\).
3. \(\ln(S/K) \approx (S-K)/S\) when \(S\) and \(K\) are close.

So \(d_2 \approx \dfrac{S-K}{S\,\sigma\sqrt{T}}\), and \(S\sigma\sqrt{T}\) is exactly the "typical move" in dollars from lesson 2.

**Check (gold example from lesson 2):** \(S = 4501.50\), \(K = 4500\), \(\sigma = 15\%\), 5 minutes.

| | \(d\) | \(q\) |
|---|---|---|
| Exact Black-Scholes \(d_2\) | 0.72014 | 76.428% |
| Lesson 2 shortcut | 0.72025 | 76.432% |

The difference is in the fourth decimal place. Far smaller than any spread.

## A binary is the slope of a call price

Buy a call struck at \(K - h\), sell one struck at \(K + h\), and divide by \(2h\). If the price finishes well above \(K\) you collect $1; well below, $0. As \(h \to 0\) this "call spread" becomes a binary:

\[
\text{binary}(K) = -\frac{\partial C}{\partial K}
\]

Numerically, with the same gold inputs:

| \(h\) | Call spread / \(2h\) |
|---|---|
| $1.00 | 0.7560 |
| $0.50 | 0.7622 |
| $0.10 | 0.7642 (binary: 0.7643) |

**Why it matters:** if a venue lists both vanilla options and binaries on the same underlying, they must agree through this relation. And a ladder of binaries at many strikes is a picture of the market's whole probability distribution (Breeden & Litzenberger, 1978; see [papers](../papers.md)):

\[
P(K_1 \le S_T < K_2) = \text{binary}(K_1) - \text{binary}(K_2)
\]

That is why a ladder whose prices rise with the strike is an arbitrage ([lesson 5](05-stat-arb.md)): it would imply a negative probability.

## "Risk-neutral" price vs real-world probability

Black-Scholes prices use the interest rate \(r\) as the drift, not the asset's real expected return \(\mu\). In general the **price** of a binary and the **real chance** it pays differ by a risk premium.

Over short windows that gap almost vanishes. A drift \(\mu\) shifts \(d\) by \(\mu\sqrt{T}/\sigma\). Over 15 minutes with \(\sigma = 15\%\):

| Annual drift \(\mu\) | Shift in \(d\) | Fair value of an at-the-money contract |
|---|---|---|
| 5% | 0.0018 | 50.07% |
| 20% (a strong bull year) | 0.0071 | 50.28% |

Even a 20%-a-year trend is worth under 0.3 cents on a 15-minute contract. **On these horizons, you cannot get edge from "gold tends to go up".** Edge has to come from volatility, timing near expiry, or other traders' mistakes.

## Up + Down = 1, and prices are martingales

- **Parity.** One "Up" plus one "Down" always pays exactly $1, so their fair prices sum to $1 (less any fees). Lesson 5's first arbitrage is a breach of this.
- **Martingale.** In a fair market, today's price equals the expected value of tomorrow's price. A contract at 0.60 has an expected future price of 0.60: its likely moves up and down cancel out on average. **A trend in the contract's own price is not a signal by itself;** only information the price has not yet absorbed is.

## Exercise

Gold at $4,498, strike $4,500, 10 minutes left, volatility 15% a year. (a) Typical move over 10 minutes? (b) \(q\) for "Up"? (c) Fair price of "Down"?

??? success "Answer"
    (a) Per minute: \(4500 \times 0.15 / \sqrt{525{,}600} \approx \$0.93\); over 10 minutes \(0.93 \times \sqrt{10} \approx \$2.94\).
    (b) \(d = -2 / 2.94 \approx -0.68\), so \(q = \Phi(-0.68) \approx 24.8\%\).
    (c) \(1 - 0.248 = 0.752\), i.e. about 75 cents.

Code: `binopt.q_up` (the short-horizon form above)
