# binary-options

Education, research and learnings on short-horizon binary (prediction) markets, such as "BTC / gold up or down in 15 minutes". The write-up is a MkDocs site; the research code lives next to it.

- **Docs site:** `docs/` (published with GitHub Pages)
- **Library:** `src/binopt/`: P(up) model, Kelly sizing, calibration, backtest helper
- **Research scripts:** `notebooks/`
- **Data:** `data/` (local only, git-ignored)

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest numpy pandas
pytest                 # model + calibration checks
mkdocs serve           # live preview at http://127.0.0.1:8000
```

Start with `docs/plan.md`: a 12-hour plan with a go / no-go test.

Not financial advice. Personal research notes.
