from pathlib import Path

from src.matcher.data_gen import generate


def test_generator_counts_and_reproducibility(tmp_path: Path) -> None:
    first = tmp_path / "first"
    second = tmp_path / "second"

    counts = generate(first, seed=42)
    generate(second, seed=42)

    assert counts == {
        "candidates": 300,
        "jobs": 60,
        "application_outcomes": 1200,
    }

    expected_files = {"candidates.jsonl", "jobs.jsonl", "application_outcomes.jsonl"}
    assert {p.name for p in first.iterdir()} == expected_files
    for filename in expected_files:
        assert (first / filename).read_bytes() == (second / filename).read_bytes()


def test_timestamp_window_spans_six_months(tmp_path: Path) -> None:
    generate(tmp_path, seed=42)
    rows = [
        line
        for line in (tmp_path / "application_outcomes.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    timestamps = [row.split('"applied_at":"', 1)[1].split('"', 1)[0] for row in rows]
    dates = sorted(timestamp[:10] for timestamp in timestamps)
    assert dates[0] >= "2025-01-01"
    assert dates[-1] <= "2025-06-30"
    assert dates[0] < dates[-1]
