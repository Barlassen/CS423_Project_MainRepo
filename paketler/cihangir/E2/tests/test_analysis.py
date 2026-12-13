import math

import numpy as np
import pandas as pd
import pytest

from docloc_analysis import tables

COLUMNS = ["sample_id", "dataset", "split", "background", "doc_type", "condition",
           "ji", "corner_err", "time_ms", "ok", "px0", "py0", "px1", "py1", "px2", "py2", "px3", "py3"]
GT = np.array([[60, 40], [260, 40], [260, 200], [60, 200]], np.float32)


def frame_list():
    frames = []
    for bg in ("background01", "background05"):
        for i in range(3):
            frames.append((f"{bg}_letter005_{i + 1:04d}", "smartdoc", bg, ""))
    for cond in ("TS", "HA", "PS", "CA"):
        for i in range(2):
            frames.append((f"01_alb_id_{cond}01_{i + 1:02d}", "midv500", "", cond))
    return frames


def write_run(final_dir, name, ji_of, offset=0.0):
    rows = []
    for sid, dataset, bg, cond in frame_list():
        ji = ji_of(sid)
        ok = ji > 0
        p = GT + offset if ok else np.full((4, 2), np.nan)
        rows.append([sid, dataset, "test", bg, "letter" if dataset == "smartdoc" else "01_alb_id", cond,
                     ji, 0.1 if ok else np.nan, 5.0, ok, *p.reshape(-1)])
    d = final_dir / name
    d.mkdir(parents=True)
    path = d / ("per_frame.csv.gz" if name.endswith("s1") else "per_frame.csv")
    pd.DataFrame(rows, columns=COLUMNS).to_csv(path, index=False)


@pytest.fixture
def final_dir(tmp_path):
    root = tmp_path / "final"
    # m1 fails on background05 and on clutter, m3 is near perfect with two seeds
    write_run(root, "m1", lambda s: 0.0 if ("background05" in s or "CA" in s) else 0.8)
    write_run(root, "m3_s0", lambda s: 0.9, offset=2.0)
    write_run(root, "m3_s1", lambda s: 1.0, offset=1.0)
    return root


def test_split_run_name():
    assert tables.split_run_name("m3_s0") == ("m3", 0)
    assert tables.split_run_name("m4_s12") == ("m4", 12)
    assert tables.split_run_name("m1") == ("m1", None)
    assert tables.method_label("m2") == "M2"


def test_load_and_group_stats(final_dir):
    results = tables.load_results(final_dir)
    assert sorted(results["run"].unique()) == ["m1", "m3_s0", "m3_s1"]
    assert tables.check_same_frames(results) == []

    agg = tables.aggregate_seeds(tables.run_stats(results))
    row = agg[(agg.method == "m3") & (agg.dataset == "smartdoc") & (agg.group == "All")].iloc[0]
    assert row["n"] == 6 and row["n_runs"] == 2
    assert row["mean_ji"] == pytest.approx(0.95)
    assert row["mean_ji_std"] == pytest.approx(np.std([0.9, 1.0], ddof=1))
    assert row["frac_ji_ge_0.9"] == pytest.approx(1.0)

    m1 = agg[(agg.method == "m1") & (agg.dataset == "smartdoc")].set_index("group")
    assert m1.loc["background05", "mean_ji"] == 0.0
    assert m1.loc["background01", "mean_ji"] == pytest.approx(0.8)
    assert m1.loc["All", "mean_ji"] == pytest.approx(0.4)
    assert math.isnan(m1.loc["All", "mean_ji_std"])
    # frames without detection have no corner error
    assert m1.loc["background05", "failures"] == 3
    assert math.isnan(m1.loc["background05", "mean_corner_err"])


def test_group_table_order_and_format(final_dir):
    agg = tables.aggregate_seeds(tables.run_stats(tables.load_results(final_dir)))
    t = tables.group_table(agg, "midv500", "mean_ji")
    assert t["groups"] == ["TS", "HA", "PS", "CA", "All"]
    md, tex = tables.render_group_table(t, agg)
    assert "| CA | 2 | 0.000 | **0.950 ± 0.071** |" in md
    assert r"\toprule" in tex and r"\bottomrule" in tex
    assert r"$0.950 \pm 0.071$" in tex
    assert tables.group_table(agg, "other") is None


def test_format_value():
    assert tables.format_value(0.75, math.nan, "frac_ji_ge_0.9") == "75.0"
    assert tables.format_value(math.nan, math.nan, "mean_ji") == "-"
    assert tables.format_value(0.5, 0.01, "mean_ji", latex=True) == r"$0.500 \pm 0.010$"


def test_write_tables(final_dir, tmp_path):
    out = tmp_path / "out"
    written = {p.name for p in tables.write_tables(tables.load_results(final_dir), out)}
    assert {"overall.md", "overall.tex", "group_stats.csv", "smartdoc_background_mean_ji.tex",
            "midv500_condition_frac_ji_ge_09.md"} <= written
    overall = (out / "overall.tex").read_text()
    assert r"\begin{table*}" in overall and "M1" in overall and "M3" in overall


def test_mismatched_frames_are_reported(final_dir):
    results = tables.load_results(final_dir)
    results = results[~((results["run"] == "m1") & (results["sample_id"] == "01_alb_id_TS01_01"))]
    warnings = tables.check_same_frames(results)
    assert len(warnings) == 1 and warnings[0].startswith("m1")


def test_per_frame_by_method_uses_lowest_seed(final_dir):
    frames = tables.per_frame_by_method(tables.load_results(final_dir))
    r = frames[(frames.method == "m3") & (frames.sample_id == "01_alb_id_CA01_01")].iloc[0]
    assert r["ji"] == pytest.approx(0.95)
    assert r["shown_run"] == "m3_s0" and r["ji_shown"] == pytest.approx(0.9)
    assert r["px0"] == pytest.approx(GT[0, 0] + 2.0)
