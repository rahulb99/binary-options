# Binary Options Research

Notes, maths and experiments on **short-horizon binary markets** such as "Will BTC / gold be up or down in 15 minutes?" on prediction-market venues (Polymarket, Kalshi).

**Goal:** in about 10-12 hours, understand how these contracts are priced, test whether a simple model of mine has any edge after spreads and fees, and decide go / no-go from paper trading, not from hope.

## How this repo is organised

| Where | What |
|---|---|
| `docs/` (this site) | Lessons, market notes, the plan, the learnings journal |
| `src/binopt/` | Small tested library: P(up) model, Kelly sizing, calibration |
| `notebooks/` | Research scripts (run cell by cell in VS Code / Jupyter) |
| `data/` | Local data only, never committed (see `data/README.md`) |

## Start here

1. [The plan](plan.md): hour-by-hour, with a go / no-go test at the end
2. [Lessons 1-3](learn/01-price-and-ev.md): the maths in the order it is needed
3. [Lessons 6-9](learn/06-black-scholes-binary.md): deeper maths (Black-Scholes, Greeks, Kelly growth and scoring, order books)
4. [Key papers](papers.md): the main research, explained simply
5. [Journal](journal/log.md): what I have learned and decided, newest first

!!! warning "Not financial advice"
    Personal research notes. Nothing here is a recommendation. Most retail strategies in these markets lose after fees; the point of this repo is to find out cheaply and honestly.
