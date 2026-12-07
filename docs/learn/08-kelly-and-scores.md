# 8. Kelly growth, log scores and KL divergence

[Lesson 3](03-sizing.md) gave the Kelly fraction. This lesson derives it, shows how much it actually earns, and links it to how forecasts are scored. The punchline: **your long-run growth rate, your log-score advantage over the market, and the "distance" between your probability and the price are the same number.**

## Deriving Kelly

You stake a fraction \(f\) of your bankroll on "Up" at price \(p\). Each dollar buys \(1/p\) shares.

- Win (chance \(q\)): bankroll multiplies by \(1 + f\,\dfrac{1-p}{p}\)
- Lose (chance \(1-q\)): bankroll multiplies by \(1 - f\)

Over many bets, the bankroll grows at the average **log** return per bet:

\[
g(f) = q \ln\!\left(1 + f\frac{1-p}{p}\right) + (1-q)\ln(1-f)
\]

Set \(g'(f) = 0\) and solve: \(f^* = \dfrac{q-p}{1-p}\), lesson 3's formula.

## The growth rate is a KL divergence

Plug \(f^*\) back in. The win multiplier becomes \(q/p\) and the loss multiplier \((1-q)/(1-p)\), so

\[
g(f^*) = q \ln\frac{q}{p} + (1-q)\ln\frac{1-q}{1-p} = D_{\mathrm{KL}}(q \,\|\, p)
\]

the **Kullback-Leibler divergence** between your probability and the price: an information-theory measure of how different two forecasts are. Kelly (1956) found this result while working on telephone channels: growth rate equals information rate.

**Example** (lesson 3): \(p = 0.70\), \(q = 0.76\). \(g(f^*) = 0.0089\) per bet: about 0.9%. Doubling the bankroll takes \(\ln 2 / 0.0089 \approx 77\) bets, **if** \(q\) is right.

## How much growth each fraction keeps

With \(f = c \cdot f^*\):

| \(c\) (fraction of Kelly) | Stake | Growth per bet | Share of maximum |
|---|---|---|---|
| 0.25 | 5% | 0.0038 | 43% |
| 0.5 | 10% | 0.0066 | 74% |
| 1 | 20% | 0.0089 | 100% |
| 1.5 | 30% | 0.0063 | 71% |
| 2 | 40% | **−0.0024** | **negative** |

Rule of thumb for small edges: growth \(\approx (2c - c^2) \times g(f^*)\). **Half Kelly keeps about three quarters of the growth; double Kelly keeps none.**

## Why fractional Kelly: when your q is wrong

Same bet, but the true probability is 0.72, not your estimated 0.76:

| You stake | Growth per bet at true \(q = 0.72\) |
|---|---|
| Quarter Kelly (5%) | +0.00090 |
| Half Kelly (10%) | +0.00071 |
| Full Kelly (20%) | **−0.00327** |
| Best possible (knowing \(q = 0.72\)) | +0.00097 |

**Overestimate your edge by 4 points and full Kelly loses money in the long run, even though every bet still has positive expected value.** Quarter Kelly still earns 93% of the best possible growth. This is the real reason to bet a fraction.

### Drawdowns

A useful continuous-time approximation (Thorp): betting \(c\) times Kelly, the chance your bankroll **ever** falls to a fraction \(x\) of its start is about \(x^{2/c - 1}\). For halving (\(x = 0.5\)):

| Betting | Chance of ever halving |
|---|---|
| Full Kelly | 50% |
| Half Kelly | 12.5% |
| Quarter Kelly | 0.8% |

## Log score: the same number again

The **log score** of a forecast is \(\ln q\) if "Up" happens and \(\ln(1-q)\) if not (higher is better; always 50% scores \(\ln 0.5 \approx -0.693\)).

If your \(q\) is the true probability, your expected log score minus the market's (scoring the price \(p\) as a forecast) is exactly \(D_{\mathrm{KL}}(q \,\|\, p)\): your Kelly growth rate. So:

> **Beating the market's log score is the same thing as having a Kelly growth rate above zero.**

That makes "compare my log score with the market price's log score on the same windows" a direct test of edge, before any fees.

## Proper scoring rules

A scoring rule is **proper** if reporting your honest probability gives the best expected score: you cannot gain by exaggerating. Brier and log scores are proper (Gneiting & Raftery, 2007). "Percent of calls right" is not: it rewards rounding everything to 0 or 1.

Brier punishes confident mistakes mildly (worst case 1); log score punishes them without limit (\(\ln 0 = -\infty\)). Use log score to catch a model that says 99% too often; this is another reason to cap \(q\) (lesson 2).

## Brier score, decomposed

Murphy (1973) split the Brier score into three parts:

\[
\text{Brier} = \underbrace{\text{reliability}}_{\text{calibration error, lower is better}} - \underbrace{\text{resolution}}_{\text{how much forecasts usefully vary, higher is better}} + \underbrace{\text{uncertainty}}_{\bar o(1-\bar o),\ \text{fixed}}
\]

- **Uncertainty** depends only on the base rate \(\bar o\): 0.25 when Up and Down are equally common.
- **Always saying 50%**: perfectly calibrated (reliability 0) but no resolution, so it scores exactly the uncertainty, 0.25. That is the benchmark in [lesson 4](04-calibration.md).
- A good model needs **both**: calibration (lesson 4's table) and resolution (forecasts that move away from 50% when it is justified).

## Exercise

A 50-cent contract, your \(q = 0.55\), no fees. (a) Kelly fraction? (b) Growth per bet at full Kelly? Bets to double? (c) At quarter Kelly?

??? success "Answer"
    (a) \(f^* = 0.05 / 0.50 = 10\%\).
    (b) \(D_{\mathrm{KL}} = 0.55 \ln(1.1) + 0.45 \ln(0.9) \approx 0.0050\); \(\ln 2 / 0.0050 \approx 138\) bets.
    (c) Stake 2.5%, growth about 0.0022 per bet, about 317 bets to double. Slower, but it survives being wrong about \(q\).

Code: `binopt.kelly_fraction` (fraction), `binopt.brier` (Brier score)
