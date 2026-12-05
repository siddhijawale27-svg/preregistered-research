from pathlib import Path
import pandas as pd
import pytest

from src.pipeline import OUTPUT_COLUMNS, transform


FIXTURE = Path(__file__).parents[1] / "data" / "synthetic" / "fixture.csv"


def test_synthetic_fixture_output_contract():
    result = transform(FIXTURE)
    assert list(result.columns) == OUTPUT_COLUMNS
    assert len(result) == 4  # duplicate and missing outcome are removed
    assert result["participant_id"].is_unique
    assert result["outcome"].notna().all()
    assert result["outcome_centered"].mean() == pytest.approx(0.0)


def test_missing_required_column_fails(tmp_path):
    bad = tmp_path / "bad.csv"
    pd.DataFrame({"participant_id": ["x"], "group": ["A"]}).to_csv(bad, index=False)
    with pytest.raises(ValueError, match="Missing required columns"):
        transform(bad)
