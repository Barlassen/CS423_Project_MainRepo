
## M2 and error analysis

```bash
python scripts/tune_m2.py --every-nth 10 --jobs 4     # thresholds, validation split
python scripts/sensitivity.py --method m2             # also works for m1
python scripts/error_analysis.py --runs results/final
```

- `results/m2_tuning/`, `results/m2/`: threshold grid and test results of M2
- `results/sensitivity/`: JI when one threshold changes
- `results/error_analysis/`: JI by background, condition and failure category,
  with galleries of the worst frames
