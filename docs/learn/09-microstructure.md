# 9. Order books and market microstructure

Lessons 1-8 asked "what is the contract worth?". This one asks "what does it cost to trade it, and who is on the other side?". On short binaries the answer to the second question often decides whether an edge survives.

Venue details below were last checked 2026-12-07; fee rules in particular change often.

## The book is a mirror

A binary has two sides, YES ("Up") and NO ("Down"), and \(\text{YES} + \text{NO} = \$1\). So every order on one side is also an order on the other:

> A bid for YES at \(x\) is the same as an offer to sell NO at \(1 - x\).

**Kalshi** uses this directly: its order-book API returns only **bids**, for YES and for NO, and leaves you to derive the asks ([docs](https://docs.kalshi.com/getting_started/orderbook_responses)). **Polymarket** can also match two *buyers*, one of YES at 0.60 and one of NO at 0.40, by minting a fresh YES + NO pair from their $1 combined ([docs](https://docs.polymarket.com/concepts/prices-orderbook)).

### Worked example: reading a Kalshi-style book

| YES bids | NO bids |
|---|---|
| 0.42 × 150 | 0.56 × 120 |
| 0.41 × 300 | 0.55 × 200 |
| | 0.54 × 300 |

Convert NO bids to YES asks with \(1 - x\):

| YES bid | YES ask |
|---|---|
| **0.42 × 150** | **0.44 × 120** |
| 0.41 × 300 | 0.45 × 200 |
| | 0.46 × 300 |

- **Spread:** \(0.44 - 0.42 = 2\) cents. **Mid:** 0.43.
- To bet "Down" you can buy NO at 0.58 (the mirror of the 0.42 YES bid). Always check both routes; on Polymarket they can differ briefly.

## Better than the mid: the micro-price

The mid ignores size. With 150 wanting to buy at 0.42 and only 120 offered at 0.44, the next move is more likely up. The **micro-price** weights each side by the *other* side's size (a simple form of Stoikov, 2018):

\[
\text{micro} = \frac{\text{bid} \times \text{ask size} + \text{ask} \times \text{bid size}}{\text{bid size} + \text{ask size}}
= \frac{0.42 \times 120 + 0.44 \times 150}{270} \approx 0.4311
\]

Slightly above the 0.43 mid. Compare your \(q\) with the micro-price, not the last trade: the last trade may be minutes old.

## What a trade really costs

### 1. Spread

Buying at the ask and later selling at the bid loses the full spread, here 2 cents, before fees. If you hold to expiry you pay only half of it (ask minus mid), relative to fair value.

### 2. Depth: walking the book

Buying 300 YES fills 120 at 0.44, then 180 at 0.45: **average 0.446**. Buying 500 also takes 180 at 0.46: **average 0.4512**. Size moves your price against you, so the Kelly stake from [lesson 8](08-kelly-and-scores.md) is often capped by depth, not by bankroll.

### 3. Fees

**Kalshi** baseline taker fee per order: \(\lceil 0.07 \times C \times P(1-P) \rceil\) in dollars, rounded up to the next cent, where \(C\) is contracts and \(P\) the price. Some markets also charge makers at a quarter of that rate, and some use other multipliers ([fee schedule](https://kalshi.com/docs/kalshi-fee-schedule.pdf)).

| Price | Taker fee per contract (100-lot) | Fee on a 1-contract order |
|---|---|---|
| 0.50 | 1.75¢ | 2¢ |
| 0.90 | 0.63¢ | 1¢ |
| 0.97 | 0.21¢ | **1¢ (a third of the 3¢ upside)** |

Rounding up to the cent makes tiny orders expensive, especially at extreme prices.

**Polymarket** added taker-only fees to 15-minute crypto markets in January 2026 and pays part of them to makers as rebates ([The Block](https://www.theblock.co/news/business/2026-01-06-polymarket-adds-taker-fees-to-15-minute-crypto-markets-to-fund-liquidity-rebates-384461), [docs](https://docs.polymarket.com/developers/market-makers/maker-rebates-program)). Reports describe the fee as symmetric around 50 cents (a trade at 30¢ pays the same as one at 70¢). Check the current rate for the gold markets before trading.

### Putting it together

Buying 300 at an average 0.446 with a Kalshi taker fee of about 1.7 cents, you need \(q > 0.463\): about **3.3 points above the 0.43 mid** before you make money. That is the bar lessons 2-8 have to clear.

## Why spreads exist: adverse selection

A market maker who quotes both sides earns the spread from ordinary traders, but loses to traders who know more. The spread is set so the two balance. **Glosten & Milgrom (1985)** modelled exactly this, for an asset worth either $0 or $1: a binary.

Say a share \(\alpha\) of traders know the outcome, the rest buy or sell at random, and the market maker's current probability is \(\mu\). Breaking even against both groups gives

\[
\text{ask} = \frac{\mu(1+\alpha)}{\mu(1+\alpha) + (1-\mu)(1-\alpha)}, \qquad
\text{bid} = \frac{\mu(1-\alpha)}{\mu(1-\alpha) + (1-\mu)(1+\alpha)}
\]

and the spread is about \(4\alpha\,\mu(1-\mu)\).

| \(\mu\) | Spread with 4% informed | Spread with 10% informed |
|---|---|---|
| 0.50 | 4.0¢ | 10.0¢ |
| 0.70 | 3.4¢ | 8.4¢ |
| 0.90 | 1.4¢ | 3.6¢ |
| 0.97 | 0.5¢ | 1.2¢ |

Three lessons from this:

1. **A wide spread means the market fears informed traders**, not that the market maker is greedy.
2. **Spreads in cents shrink toward 0 and 1**, shaped like \(\mu(1-\mu)\), the same shape as Kalshi's fee and as the payoff variance from [lesson 7](07-greeks.md).
3. **Each trade moves the price.** After a buy the market maker's \(\mu\) rises to the old ask. Kyle (1985) measures this as "lambda": price change per contract of net buying. You can estimate it from your recorder by regressing changes in the mid on signed volume.

## Who is "informed" in a 15-minute market?

Mostly: **whoever sees the underlying price first.** Combine [lesson 7's](07-greeks.md) delta with gold's typical move per second (about $0.12 at 15% volatility). With gold sitting on the strike, fair value moves this much in a typical interval:

| Minutes left | In 0.1 s | In 1 s | In 5 s |
|---|---|---|---|
| 15 | 0.4¢ | 1.3¢ | 3.0¢ |
| 5 | 0.7¢ | 2.3¢ | 5.2¢ |
| 1 | 1.6¢ | **5.2¢** | 11.5¢ |

A maker quoting 2 cents wide in the last minute with quotes one second stale is routinely behind fair value by more than the half-spread. Fast traders "snipe" those stale quotes. Budish, Cramton & Shim (2015) show this latency race is built into continuous order books. Polymarket's 15-minute taker fees were reported as a response to it ([Finance Magnates](https://www.financemagnates.com/cryptocurrency/polymarket-introduces-dynamic-fees-to-curb-latency-arbitrage-in-short-term-crypto-markets/)).

**For you:** if your price feed is slower than the fastest bots, do not compete on speed near expiry. If you post quotes, widen them or pull them in the final minutes and around data releases.

## Maker or taker?

| | Taker (hit the ask) | Maker (post a limit order) |
|---|---|---|
| Pays | Spread + taker fee | Usually little or no fee; may earn rebates |
| Gets filled | Always, at a known price | Only if someone trades with you |
| Main risk | Paying too much | **Adverse selection**: you tend to get filled just before the price moves against you |

A resting order's expected value is roughly

\[
P(\text{fill}) \times \big(\text{half-spread} - \text{adverse selection}\big) + \text{rebate}
\]

Bürgi, Deng & Whelan found Kalshi makers earned more than takers on average (see [papers](../papers.md)). But being a maker only pays if your quotes are not stale.

When the spread is one tick (1 cent) you cannot improve the price, only join the queue. Then **queue position** decides whether you get filled before the price moves.

## Measuring it in your own data

Your recorder (plan, block 5) should capture enough to compute these. For a fill at price \(f\) at time \(t\), with side \(+1\) for a buy and \(-1\) for a sell:

| Measure | Formula | Tells you |
|---|---|---|
| Effective spread | \(2\,\lvert f - \text{mid}_t \rvert\) | What you really paid |
| Markout at \(h\) | \(\text{side} \times (\text{mid}_{t+h} - f)\) | Did the price move your way after the fill? Check at \(h\) = 5 s, 30 s, 60 s |
| Realised spread | \(2 \times \text{side} \times (f - \text{mid}_{t+h})\) | What the liquidity provider kept |
| Price impact | Effective − realised | What the trade revealed |

**Consistently negative markouts on your fills mean you are the one being adversely selected.** That is the clearest early warning sign, and it shows up long before 500 windows of profit and loss do.

### When you only have trade prices: the Roll estimate

Historical data is mostly trades, not quotes ([mechanics](../markets/mechanics.md)). Prices bounce between bid and ask, which makes consecutive price changes negatively correlated. Roll (1984):

\[
\text{spread} \approx 2\sqrt{-\operatorname{Cov}(\Delta p_t,\ \Delta p_{t-1})}
\]

A covariance of \(-0.0001\) implies a spread of about 2 cents. Use it only as a rough check: near expiry, real moves in fair value swamp the bounce.

### Recording spec, updated

One snapshot per minute is too coarse for the final minutes. Record:

- Every book change, or at least one snapshot per second in the last 3 minutes of each window: best 3 levels each side with sizes
- Every trade: time, price, size, **which side was the aggressor**
- Your underlying feed and the venue's settlement reference, timestamped on the same clock

## Exercise

Book: YES bids 0.61 × 200, 0.60 × 400; NO bids 0.37 × 100, 0.36 × 250.

(a) Best YES ask, mid and spread? (b) Micro-price? (c) Average price to buy 250 YES? (d) With Kalshi's taker fee, the \(q\) you need to break even on that purchase? (e) In the Glosten-Milgrom model with \(\mu = 0.62\), what share of informed traders would justify this spread?

??? success "Answer"
    (a) Asks are \(1 - 0.37 = 0.63\) (×100) and \(1 - 0.36 = 0.64\) (×250). Mid 0.62, spread 2¢.
    (b) \((0.61 \times 100 + 0.63 \times 200) / 300 \approx 0.6233\): the bigger bid pushes it above the mid.
    (c) 100 at 0.63 and 150 at 0.64: \((63 + 96) / 250 = 0.636\).
    (d) Fee about \(0.07 \times 0.636 \times 0.364 \approx 1.6\)¢, so \(q > 0.652\): 3.2 points above the mid.
    (e) \(4\alpha \times 0.62 \times 0.38 = 0.02\) gives \(\alpha \approx 2.1\%\).

Code: not in the library yet.
