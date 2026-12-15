
### Preparing the data

```bash
python scripts/prepare_smartdoc.py
python scripts/prepare_midv500.py    # converts frames to JPEG and deletes the zips
```

SmartDoc is split by page: 001-003 train, 004 validation, 005 test. MIDV-500 is
used only for testing.

## Installation

Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## M1 and evaluation

Evaluate any method on the test sets:

```bash
python -m docloc_core.evaluate \
    --method docloc_core.methods.m1_contour:ContourM1 \
    --sets smartdoc:test midv500:test --out ~/CS423/results/final/m1
```

This writes `per_frame.csv` and `summary.json`. The rules are in
[docs/protocol.md](docs/protocol.md).

`python scripts/tune_m1.py` searches the two M1 thresholds on the validation
split. The grid is in `results/m1_tuning/`, the test results in `results/m1/`.
