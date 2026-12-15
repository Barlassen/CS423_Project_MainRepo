# Where Does Geometry Break?

Classical vs. learned document localization for smartphone scanning.
CS 423 Computer Vision, Fall 2026, Track A.

Given a phone photo of a document, each method returns the four page corners,
which are then used to rectify the page. We compare two classical pipelines
(contour, Hough lines) with two learned models (segmentation, corner heatmaps)
under one evaluation protocol.

## Team

| Member | Responsibility |
|---|---|
| Gürsel | Data pipeline, evaluation code, M1 contour baseline |
| Cihangir | M2 Hough quadrilateral search, error analysis |
| Barlas Şen | M3 segmentation, M4 corner heatmaps, full evaluation |

## Installation

Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows (Git Bash): source .venv/Scripts/activate
pip install -e ".[dev]"
pytest
```

## Data

Datasets are not stored in the repository. Set `DOCLOC_DATA` to the data folder
(default `~/CS423/data`); the layout is described in
[docs/protocol.md](docs/protocol.md).

### Download

```bash
scripts/download_data.sh            # SmartDoc and MIDV-500
scripts/download_data.sh smartdoc   # only one of them
```

The script needs `curl`, `tar` and `unzip`, and can be run again after an
interruption; finished parts are skipped.

- **SmartDoc 2015 Challenge 1**, release v2.0.0 from
  <https://github.com/jchazalon/smartdoc15-ch1-dataset>. The script downloads
  `frames.tar.gz` and `sha256.chksum` from
  `https://github.com/jchazalon/smartdoc15-ch1-dataset/releases/download/v2.0.0/`,
  checks the SHA-256 of the archive, extracts it to `raw/smartdoc/` and deletes
  the archive.
- **MIDV-500**, from `ftp://smartengines.com/midv-500/dataset/`. We use ten of the
  50 document types, with all their clips:

  ```
  01_alb_id  06_bra_passport  11_cze_passport  16_deu_passport_new  21_esp_id_old
  26_hrv_drvlic  31_jpn_drvlic  36_pol_drvlic  41_srb_passport  46_ury_passport
  ```

  There is no checksum file, so each zip is tested with `unzip -t` and only then
  recorded as complete in `raw/indirme.log`. Each zip is about 650 MB; run
  `prepare_midv500.py` (below) to extract them and free the space.

### Prepare

```bash
python scripts/prepare_smartdoc.py
python scripts/prepare_midv500.py    # converts frames to JPEG and deletes the zips
```

SmartDoc is split by page: 001-003 train, 004 validation, 005 test. MIDV-500 is
used only for testing.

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
