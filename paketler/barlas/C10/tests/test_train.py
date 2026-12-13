import json

from docloc_learned import train


def test_training_loop_runs(fake_root, monkeypatch):
    # every_nth=1 so the tiny fake set is used as is
    out = fake_root / "run"
    train.main(["--model", "m3", "--out", str(out), "--epochs", "1", "--batch-size", "2",
                "--every-nth", "1", "--data-root", str(fake_root), "--workers", "0",
                "--device", "cpu", "--no-pretrained"])
    metrics = json.loads((out / "metrics.json").read_text())
    assert (out / "best.pt").exists()
    assert metrics["best_epoch"] == 1 and metrics["n_train"] == 6 and metrics["n_val"] == 4
    assert 0.0 <= metrics["best_val_ji"] <= 1.0
