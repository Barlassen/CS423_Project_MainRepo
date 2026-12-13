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
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Data

Datasets are not stored in the repository. They go to `$DOCLOC_DATA`
(default `~/CS423/data`).

```bash
bash scripts/download_data.sh            # both datasets
bash scripts/download_data.sh smartdoc   # only one of them
```

- [SmartDoc 2015 Challenge 1](https://github.com/jchazalon/smartdoc15-ch1-dataset), v2.0.0
- MIDV-500 (`ftp://smartengines.com/midv-500/dataset/`), ten of the 50 document types

The script needs `curl`, `tar` and `unzip`. It skips finished parts when rerun.

Then build the frame indexes:

```bash
python scripts/prepare_smartdoc.py
python scripts/prepare_midv500.py    # converts frames to JPEG and deletes the zips
```

SmartDoc is split by page: 001-003 train, 004 validation, 005 test. MIDV-500 is
used only for testing.
