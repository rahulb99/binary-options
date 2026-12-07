# Key papers, explained simply

The most cited and most relevant research behind short-horizon binary markets. Each one gets a **like I'm 5** explanation, then what it means for 15-minute gold and BTC contracts.

!!! note "About the citation counts"
    Counts are from [Crossref](https://www.crossref.org/), checked 2026-12-07. Crossref counts only citations between journals it tracks, so its figures are lower than Google Scholar's, often several times lower, and very low for older journals (Brier 1950 shows only 13 there, though it is a standard reference). Use them to compare papers, not as absolute numbers.

## If you read only three

1. **Wolfers & Zitzewitz (2004)**: why market prices are good forecasts.
2. **Snowberg & Wolfers (2010)**: the one bias you should expect to see.
3. **Bürgi, Deng & Whelan (2025-26)**: the same questions, studied on Kalshi.

## Summary table

| Paper | Year | Crossref citations | One-line takeaway |
|---|---|---|---|
| Black & Scholes | 1973 | 20,422 | Fair price of an option, binaries included |
| Kyle | 1985 | 7,529 | How much each trade moves the price |
| Gneiting & Raftery | 2007 | 5,180 | Score forecasts so that honesty pays |
| Glosten & Milgrom | 1985 | 4,776 | Spreads exist because some traders know more |
| Breeden & Litzenberger | 1978 | 1,812 | Option prices at many strikes reveal the market's probabilities |
| Roll | 1984 | 1,415 | Estimate the spread from trade prices alone |
| Kelly | 1956 | 1,189 | How much to bet when you have an edge |
| Wolfers & Zitzewitz | 2004 | 849 | Prediction-market prices are good forecasts |
| Budish, Cramton & Shim | 2015 | 727 | Continuous order books reward speed; stale quotes get sniped |
| Avellaneda & Stoikov | 2008 | 419 | How a market maker should set its quotes |
| Thaler & Ziemba | 1988 | 392 | Long shots are overpriced at the racetrack |
| Hanson | 2003 | 317 | A robot market maker for prediction markets |
| Snowberg & Wolfers | 2010 | 264 | Long shots are overpriced because people misjudge small chances |
| Berg, Nelson & Rietz | 2008 | 222 | Election markets beat polls about three times in four |
| Manski | 2006 | 203 | Price is only a rough guide to what traders believe |
| Wolfers & Zitzewitz | 2006 | 140 (NBER) | ...but in practice it is usually close |
| Page & Clemen | 2013 | 55 | Prices are well calibrated when expiry is near |
| Stoikov | 2018 | 45 | A better "fair price" than the mid: the micro-price |
| Rothschild & Sethi | 2016 | 25 | Who actually trades in a prediction market |
| Brier | 1950 | 13 (undercounted) | The Brier score |
| Bürgi, Deng & Whelan | 2025-26 | new working paper | Kalshi: accurate prices, longshot bias, makers beat takers |

---

## Pricing: what is a binary worth?

### Black & Scholes (1973), *The Pricing of Options and Corporate Liabilities*
[Journal of Political Economy](https://doi.org/10.1086/260062) · 20,422 citations

**Like I'm 5:** Imagine a ticket that pays you a dollar if a toy's price ends up higher than a line drawn today. Black and Scholes found a recipe for what that ticket should cost. You only need three things: how far the price is from the line, how much the price usually wiggles, and how long until we check.

**What it means here:** The fair price of a binary is \(\Phi(d_2)\). Over 15 minutes it is the same as lesson 2's \(q\) formula. See [lesson 6](learn/06-black-scholes-binary.md).

### Breeden & Litzenberger (1978), *Prices of State-Contingent Claims Implicit in Option Prices*
[Journal of Business](https://doi.org/10.1086/296025) · 1,812 citations

**Like I'm 5:** Say the shop sells tickets for "price ends above 10", "above 11", "above 12", and so on. The difference between two neighbouring ticket prices tells you how likely the crowd thinks it is that the price lands between those two lines. Put them all together and you can see the crowd's guess about every possible ending.

**What it means here:** A Kalshi strike ladder *is* this picture. Neighbouring prices must fall as the strike rises, or the market is implying a negative probability, which is an [arbitrage](learn/05-stat-arb.md).

---

## Are prices good forecasts?

### Wolfers & Zitzewitz (2004), *Prediction Markets*
[Journal of Economic Perspectives](https://doi.org/10.1257/0895330041371321) · 849 citations

**Like I'm 5:** When lots of people bet small amounts on "will this happen?", the price of the bet becomes a pretty good guess of how likely it is. Often it is better than asking a few experts, because everyone's little bits of knowledge get mixed together.

**What it means here:** Start from the assumption that the price is right. Your edge has to come from somewhere specific (faster data, better volatility estimates, other traders' known biases), not from a general feeling.

### Manski (2006), *Interpreting the Predictions of Prediction Markets*
[Economics Letters](https://doi.org/10.1016/j.econlet.2006.01.004) · 203 citations

**Like I'm 5:** If a bet costs 70 cents, does that mean the crowd thinks it's 70% likely? Not exactly. Manski showed the price only tells you roughly where the middle of the crowd's beliefs sits, and nothing about how much people disagree. When the price is above 50 cents, most bettors actually believe the chance is *higher* than the price.

**What it means here:** Treat "price = probability" as an approximation with a margin, not a fact.

### Wolfers & Zitzewitz (2006), *Interpreting Prediction Market Prices as Probabilities*
[NBER working paper 12200](https://www.nber.org/papers/w12200) · 140 citations

**Like I'm 5:** Manski said the price *could* be far from what people believe. Wolfers and Zitzewitz checked what happens with more realistic bettors, who dislike risk a bit, and found the price usually ends up close to the average belief, though it can be slightly off.

**What it means here:** "Price ≈ probability" is a good working assumption. Look for small, systematic biases (next section) rather than big gaps.

### Berg, Nelson & Rietz (2008), *Prediction Market Accuracy in the Long Run*
[International Journal of Forecasting](https://doi.org/10.1016/j.ijforecast.2008.03.007) · 222 citations

**Like I'm 5:** A university in Iowa ran a real-money betting market on US elections for many years. When researchers compared it with 964 opinion polls, the market's prediction was closer to the real result about 74% of the time, and it did best when the election was still months away.

**What it means here:** Even small markets with modest stakes aggregate information well. Note that some researchers dispute how much better than polls they really are (Erikson & Wlezien, 2008). The 74% figure is as reported by the authors in [later work](https://iemweb.biz.uiowa.edu/about-iem/research/prediction-market-accuracy-in-the-long-run/).

### Page & Clemen (2013), *Do Prediction Markets Produce Well-Calibrated Probability Forecasts?*
[Economic Journal](https://doi.org/10.1111/j.1468-0297.2012.02561.x) · 55 citations

**Like I'm 5:** Bets that settle soon are priced about right. Bets on things far in the future get squashed toward 50-50: near-certain things look too cheap and long shots look too expensive. One likely reason is that money locked up in a bet for months could have been earning something elsewhere.

**What it means here:** 15-minute contracts are the "settles soon" case, so **expect them to be well calibrated and hard to beat.** This paper is the main reason this project has a go / no-go test.

---

## The favourite-longshot bias

### Thaler & Ziemba (1988), *Anomalies: Parimutuel Betting Markets: Racetracks and Lotteries*
[Journal of Economic Perspectives](https://doi.org/10.1257/jep.2.2.161) · 392 citations

**Like I'm 5:** At horse races, people pay too much to bet on horses that almost never win, and too little on the favourites. So betting on long shots loses a lot more money, on average, than betting on favourites.

**What it means here:** Expect cheap contracts (say 3-10 cents) to be overpriced: they win less often than their price says. Buying lottery-ticket contracts is the classic way to lose.

### Snowberg & Wolfers (2010), *Explaining the Favorite-Long Shot Bias: Is it Risk-Love or Misperceptions?*
[Journal of Political Economy](https://doi.org/10.1086/655844) · 264 citations

**Like I'm 5:** Why do people overpay for long shots? Either they just enjoy taking risks, or their brains see small chances as bigger than they really are. Using a large dataset of horse-race bets, including bets on which horses finish first *and* second, they found it is mostly the second: people misjudge small chances, as Prospect Theory predicts.

**What it means here:** It is a human-perception bias, so it should show up in any market full of people, including Polymarket and Kalshi. The next paper finds exactly that.

### Bürgi, Deng & Whelan (2025-26), *Makers and Takers: The Economics of the Kalshi Prediction Market*
[CESifo working paper](https://www.ifo.de/en/cesifo/publications/2025/working-paper/makers-and-takers-economics-kalshi-prediction-market) ([UCD version](https://www.ucd.ie/economics/t4media/WP2025_19.pdf), [GWU version](https://www2.gwu.edu/~forcpgm/2026-001.pdf)) · too new for a meaningful count

**Like I'm 5:** They looked at more than 300,000 Kalshi contracts. Prices were mostly right, and got more right as the end approached. But cheap contracts won less often than their price said, and expensive ones won a little more often. People who post offers and wait ("makers") did better than people who grab the offers already there ("takers").

**What it means here:** The closest study to this project. My reading (not the authors' advice): if you trade, prefer posting limit orders to paying the ask, and be sceptical of cheap long shots. I summarised this from the paper's abstracts; check the PDFs for exact returns by price band and fees.

---

## Sizing and scoring

### Kelly (1956), *A New Interpretation of Information Rate*
[Bell System Technical Journal](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) · 1,189 citations

**Like I'm 5:** If you have a small advantage in a game, how much should you bet each time so your pile grows fastest without ever going broke? Kelly, a telephone engineer, worked out the answer: bet a fraction equal to your advantage divided by what you'd win. Bet more and you grow slower, and much more and you shrink.

**What it means here:** [Lessons 3](learn/03-sizing.md) and [8](learn/08-kelly-and-scores.md). Growth rate equals the information gap between your probability and the price.

### Brier (1950), *Verification of Forecasts Expressed in Terms of Probability*
[Monthly Weather Review](https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2) · 13 on Crossref (heavily undercounted)

**Like I'm 5:** A weather forecaster says "70% chance of rain". How do we know if they're good? Brier's idea: after each day, take the gap between the forecast and what happened (1 for rain, 0 for none), square it, and average over many days. Smaller is better.

**What it means here:** The Brier score in [lesson 4](learn/04-calibration.md). Always saying 50% scores 0.25; your model must beat that, and beat the market price's own score.

### Gneiting & Raftery (2007), *Strictly Proper Scoring Rules, Prediction, and Estimation*
[Journal of the American Statistical Association](https://doi.org/10.1198/016214506000001437) · 5,180 citations

**Like I'm 5:** Some ways of scoring guesses reward fibbing, like saying "90%!" when you really think 70%. A "proper" scoring rule is one where telling the truth always gets you the best score on average. Brier and log scores are proper; "how many did I get right" is not.

**What it means here:** Judge your model with Brier or log score, never with hit rate. See [lesson 8](learn/08-kelly-and-scores.md).

---

## How the market works

### Hanson (2003), *Combinatorial Information Market Design*
[Information Systems Frontiers](https://doi.org/10.1023/A:1022058209073) · 317 citations; follow-up [2007](https://doi.org/10.5750/jpm.v1i1.417) · 176

**Like I'm 5:** A market needs someone to trade with. Hanson designed a robot shopkeeper that always offers a price, nudges it up when people buy and down when they sell, and can never lose more than a fixed amount. His "logarithmic market scoring rule" became the standard design for automated prediction markets.

**What it means here:** Background on how automated market makers set prices. Kalshi and Polymarket now run order books, where the spread and depth you face come from other traders.

### Rothschild & Sethi (2016), *Trading Strategies and Market Microstructure: Evidence from a Prediction Market*
[Journal of Prediction Markets](https://doi.org/10.5750/jpm.v10i1.1179) · 25 citations

**Like I'm 5:** They looked at every single trade in a big election market (Intrade, 2012) and sorted traders into types. Some bought and sold between two betting sites to pocket price differences. Most people who bet on a side kept betting that same side, again and again.

**What it means here:** The people on the other side of your trade are not a faceless "market". Some are arbitrage bots; many are one-way believers. Know which you are likely trading against at each moment.

---

## Order books and microstructure

The maths for this section is in [lesson 9](learn/09-microstructure.md).

### Glosten & Milgrom (1985), *Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders*
[Journal of Financial Economics](https://doi.org/10.1016/0304-405X(85)90044-3) · 4,776 citations

**Like I'm 5:** A shopkeeper buys and sells marbles that are secretly worth either $0 or $1. Some customers have peeked inside the box; most haven't. The shopkeeper loses money to the peekers, so they sell a bit above their best guess and buy a bit below it. The more peekers there are, the bigger that gap (the spread).

**What it means here:** The model's asset is worth $0 or $1, exactly a binary. A wide spread is a warning that informed traders are around. Measured in cents, the spread naturally narrows for prices near 0 or 1.

### Kyle (1985), *Continuous Auctions and Insider Trading*
[Econometrica](https://doi.org/10.2307/1913210) · 7,529 citations

**Like I'm 5:** Someone who knows a secret wants to buy lots without anyone noticing. If they buy too fast, the price jumps and their secret is out. So they buy slowly, hiding among normal shoppers. Each purchase still nudges the price a little. That nudge per purchase is called "lambda".

**What it means here:** Your own orders move the price, so big orders cost more per contract. Estimate lambda from your recorded data before sizing up.

### Roll (1984), *A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market*
[Journal of Finance](https://doi.org/10.1111/j.1540-6261.1984.tb03897.x) · 1,415 citations

**Like I'm 5:** If you only see the prices people paid, not the shop's buy and sell signs, you can still guess the gap between them. Prices bounce: up when someone buys, down when someone sells. The bigger the bounce, the bigger the gap.

**What it means here:** Most prediction-market history is trades only. Roll's formula gives a rough spread estimate from it.

### Avellaneda & Stoikov (2008), *High-Frequency Trading in a Limit Order Book*
[Quantitative Finance](https://doi.org/10.1080/14697680701381228) · 419 citations

**Like I'm 5:** A shopkeeper who has bought too many marbles should lower their prices a bit so they sell some back, and one who has sold too many should raise them. This paper works out exactly how much, depending on how jumpy prices are and how much time is left.

**What it means here:** If you post quotes as a maker, shift them against your inventory so you don't pile up one side just before expiry.

### Budish, Cramton & Shim (2015), *The High-Frequency Trading Arms Race: Frequent Batch Auctions as a Market Design*
[Quarterly Journal of Economics](https://doi.org/10.1093/qje/qjv027) · 727 citations

**Like I'm 5:** When news arrives, the shopkeeper needs a moment to change the price tags, but the fastest customers rush in and grab the old prices first. The authors say this race never ends in a market that trades every instant. Their fix: collect orders for a short moment, then trade them all at once.

**What it means here:** In the final minutes of a 15-minute window, fair value moves cents per second. Stale quotes are sniped, and taker fees on Polymarket's 15-minute markets were reported as a response to this.

### Stoikov (2018), *The Micro-Price: A High-Frequency Estimator of Future Prices*
[Quantitative Finance](https://doi.org/10.1080/14697688.2018.1489139) · 45 citations

**Like I'm 5:** If there's a long line of people waiting to buy and only a few things for sale, the price is probably about to go up. The micro-price nudges the halfway price toward the side with less waiting, to guess where the price is going next.

**What it means here:** Compare your \(q\) with the micro-price, not the mid or the last trade.

---

## Further reading

- Murphy (1973), *A New Vector Partition of the Probability Score*, [Journal of Applied Meteorology](https://doi.org/10.1175/1520-0450(1973)012%3C0595:ANVPOT%3E2.0.CO;2): the Brier score decomposition in [lesson 8](learn/08-kelly-and-scores.md).
- Thorp (2008), *The Kelly Criterion in Blackjack, Sports Betting and the Stock Market*, [Handbook of Asset and Liability Management](https://doi.org/10.1016/B978-044453248-0.50015-0): the practical guide to Kelly, including drawdown maths.
