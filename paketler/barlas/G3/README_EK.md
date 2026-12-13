
## M3, M4 and full evaluation

Training (about 25 minutes per run on an Apple M2; `notebooks/train_colab.ipynb`
does the same on Colab):

```bash
python -m docloc_learned.dataset --splits train val
python -m docloc_learned.train --model m3 --seed 0 --epochs 6 --out ~/CS423/weights/m3_s0
python -m docloc_learned.train --model m4 --seed 0 --epochs 12 --out ~/CS423/weights/m4_s0
```

Evaluation, timing and demo:

```bash
python scripts/full_eval.py --skip-existing
python scripts/cpu_timing.py --frames 500
python scripts/demo.py photo.jpg --method m3 --weights ~/CS423/weights/m3_s0/best.pt --out scan.png
```

Mean JI on the test sets (M3 and M4: mean ± std over three seeds), and CPU time
per frame on one thread:

| Method | SmartDoc | MIDV-500 | Time (ms) |
|---|---:|---:|---:|
| M1 contour | 0.782 | 0.242 | 4.3 |
| M2 Hough | 0.767 | 0.690 | 14.0 |
| M3 segmentation | 0.984 ± 0.001 | 0.414 ± 0.092 | 156.9 |
| M4 corner heatmaps | 0.952 ± 0.004 | 0.275 ± 0.059 | 64.3 |

More in `results/summary_table.md` and `results/cpu_timing.md`.
