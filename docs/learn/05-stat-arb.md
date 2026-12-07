# 5. Stat-arb ideas

From safest to most useful. None is proven here; the purpose is to know what to scan for.

## 1. Structural: Up + Down below $1

If you can buy both sides for under $1 combined, one pays $1 whatever happens. Example: 0.48 + 0.50 = 0.98, so $0.02 per pair before fees. Rare and brief; bots take it; one leg may fill and the other not.

## 2. Strike-ladder consistency

On a ladder such as "gold above $4,560 / $4,562 / $4,564", the probability must fall as the strike rises. A break in that order is a pure arb. Small, and thin books limit size.

## 3. Cross-venue gaps

The same-looking contract on two venues can differ in price, but they may settle on different sources (Polymarket uses Chainlink). That is basis risk, not arb, until you have checked the rules.

## 4. Hedged volatility trade

Every price implies a volatility (see [lesson 2](02-probability-model.md)). If the market implies a larger move than you estimate, buy the contract that benefits, then hedge direction with the underlying so the bet is on volatility, not direction.

Hedge size per share: \(\varphi(d) / \text{(typical move)}\), where \(\varphi\) is the normal curve's height at \(d\).

Costs and risks:

- Spread and swap on the hedge instrument
- Near expiry the hedge size swings sharply when the price sits near the strike
- Small capacity on thin books

## Scanner spec (to build in block 6)

For each recorded snapshot, flag:

1. \(\text{ask}_{up} + \text{ask}_{down} < 1 - \text{fees}\)
2. Any ladder inversion: \(p(K_i) < p(K_{i+1})\) with \(K_i < K_{i+1}\)
3. \(|\,\sigma_{\text{implied}} - \sigma_{\text{model}}\,| / \sigma_{\text{model}} > 20\%\), net of spread
