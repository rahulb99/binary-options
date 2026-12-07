# Market mechanics, data and paper trading

Last checked 2026-12-07. Verify before relying on any item; venues change rules and fees.

## The contracts

- **Polymarket** launched 15-minute "Up or Down" contracts for gold and silver in late October 2026, with Chainlink as the settlement oracle, and said stocks and forex would follow ([Fortune](https://fortune.com/2026/10/29/polymarket-now-lets-you-bet-on-golds-price-going-up-or-down-in-the-next-15-minutes/)). Polymarket.us also lists 1-hour and daily gold up/down markets ([SailGP guide](https://www.sailgp.com/prediction-markets/commodities/gold)).
- **Kalshi** lists hourly gold "above $X" strike ladders.
- You can enter and exit before the window ends by trading at the current bid or ask. Exiting costs the spread and possibly a fee.

## Rules sheet to fill in (block 2)

| Item | Polymarket | Kalshi |
|---|---|---|
| Settlement source | | |
| How the start price is set | | |
| Tie rule (close equals start) | | |
| Fees (entry / exit / maker / taker) | | |
| Trading hours | | |
| Tick size and minimum order | | |

## Historical data: what exists and the catches

- Polymarket has price-history endpoints and a filterable trades feed. Its docs say 60-second history over several days is slow and empty past 7 days ([Data API v2](https://docs.polymarket.com/cn/api-reference/markets/get-a-tokens-price-history.md)). An older bug report found resolved markets returning only 12-hour-or-coarser history ([issue #216](https://github.com/Polymarket/py-clob-client/issues/216)); not re-checked.
- Kalshi documents bid, ask, price, volume and open-interest candles ([CryptoSlate guide](https://cryptoslate.com/?p=561817)).
- Dune offers per-fill trades and hourly bars; those tables are part of its Enterprise dataset ([Dune](https://dune.com/data/prediction-markets)). Hourly is too coarse for 15-minute work.

Catches:

1. History mostly shows trade prices, not the bid and ask you would face. Spread is the main cost on thin markets.
2. Gold 15-minute contracts are new, so there are only weeks of history.
3. A recorded fill says someone traded at that price, not that you could have at your size.

**So record live books from day one** (block 5).

## Paper trading options

- **Kalshi demo**: official, mock funds, separate login ([docs](https://docs.kalshi.com/getting_started/demo_env), [help](https://help.kalshi.com/en/articles/13823775-creating-and-using-a-demo-account)). Check whether the contracts you want are listed.
- **Polymarket**: no official simulator ([OddsShopper](https://www.oddsshopper.com/articles/prediction-markets/paper-trading-prediction-markets)). Third-party: [Prediction Hunt](https://www.predictionhunt.com/portfolio) (virtual $10,000 at live prices), [polymarket-paper-trader](https://pypi.org/project/polymarket-paper-trader).
- **Own spread-aware log**: the one to trust. See the [paper-trading protocol](../journal/paper-trading.md).
