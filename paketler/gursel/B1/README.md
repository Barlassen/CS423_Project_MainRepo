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
