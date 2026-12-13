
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
