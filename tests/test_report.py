from pathlib import Path
import sys
import pandas as pd
from docx import Document

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))
from generate_report import build_report

def test_sample_dataset_has_expected_columns():
    df = pd.read_csv(ROOT / "sample_data" / "synthetic_wait_times.csv")
    assert {"visit_id", "department", "waiting_minutes"}.issubset(df.columns)
    assert len(df) > 0
    assert (df["waiting_minutes"] >= 0).all()

def test_report_is_generated(tmp_path):
    output = tmp_path / "test_report.docx"
    result = build_report(output_path=output)
    assert result == output
    assert output.exists()
    doc = Document(output)
    text = "\n".join(p.text for p in doc.paragraphs)
    assert "Synthetic OPD Waiting-Time Summary" in text
    assert "Records analysed: 6" in text

def test_invalid_columns_raise_error(tmp_path):
    bad = tmp_path / "bad.csv"
    pd.DataFrame({"wrong": [1]}).to_csv(bad, index=False)
    try:
        build_report(csv_path=bad, output_path=tmp_path / "bad.docx")
    except ValueError as exc:
        assert "missing required columns" in str(exc)
    else:
        raise AssertionError("Expected a ValueError for missing columns")
