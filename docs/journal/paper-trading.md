# Paper-trading protocol

Simulators usually fill at the displayed price. These rules make paper results honest.

## Rules

1. Decide using only information available at the decision time.
2. Entry fills at the **ask**, exit at the **bid**, never the mid price.
3. Cap size at the depth visible at that price.
4. Charge the venue's fee on every fill.
5. Log every decision, including the ones you skip (otherwise you cannot measure selection bias).
6. Do not change the model or thresholds mid-test. Changes start a new test with a new label.

## Log columns (CSV in `data/`, never committed)

| Column | Meaning |
|---|---|
| `ts_utc` | Decision time |
| `venue`, `market_id` | Where and which contract |
| `side` | up / down / skip |
| `spot`, `strike`, `minutes_left` | Inputs to the model |
| `move_per_min`, `vol_mult` | Volatility used |
| `q` | Model probability |
| `bid`, `ask`, `depth_at_ask` | Book at decision time |
| `fee` | Fee per share |
| `edge` | `q - ask - fee` |
| `size_shares` | After the depth cap and Kelly |
| `exit_ts`, `exit_price` | Exit time and bid (or settlement 1 / 0) |
| `settle_price`, `my_feed_price` | For the oracle-difference check |
| `pnl` | Profit after fees |

## Reporting (weekly)

- Trades, win rate, average edge claimed, average realised PnL per share, standard error
- Calibration table and Brier score vs the market's Brier score
- Oracle difference: share of windows where `|settle - my_feed|` exceeds your typical edge
- Verdict against the [go / no-go test](../plan.md)
