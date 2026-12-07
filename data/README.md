# data/

Local only. Everything here except this file is git-ignored (size, licensing, and it is your trading data).

Expected files:

| File | Columns | Source |
|---|---|---|
| `gold_1m.csv` | `ts` (UTC), `close` | Your Lucera / LumeFX 1-minute feed (`signals.ohlc_1m`) |
| `books_<venue>_<date>.csv` | `ts_utc, market_id, bid, ask, depth_at_bid, depth_at_ask` | Your recorder (block 5) |
| `paper_log.csv` | See [paper-trading protocol](../docs/journal/paper-trading.md) | Your paper trades |
