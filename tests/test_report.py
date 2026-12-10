from pathlib import Path
import pandas as pd

def test_sample_dataset_has_expected_columns():
    path = Path(__file__).parents[1] / "sample_data" / "synthetic_wait_times.csv"
    df = pd.read_csv(path)
    assert {"visit_id", "department", "waiting_minutes"}.issubset(df.columns)
    assert len(df) > 0
    assert (df["waiting_minutes"] >= 0).all()

def test_generator_imports():
    import sys
    sys.path.insert(0, str(Path(__file__).parents[1]))
    import generate_report
    assert callable(generate_report.main) if hasattr(generate_report, "main") else True
