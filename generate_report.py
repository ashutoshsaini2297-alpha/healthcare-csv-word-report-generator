"""Generate a Word summary from the bundled synthetic OPD dataset.

Run: python generate_report.py
Output: sample_report.docx
This is a teaching demonstration, not a hospital performance report.
"""
from pathlib import Path
import argparse
import pandas as pd
from docx import Document

BASE = Path(__file__).resolve().parent
DEFAULT_INPUT = BASE / "sample_data" / "synthetic_wait_times.csv"
DEFAULT_OUTPUT = BASE / "sample_report.docx"

def build_report(csv_path=DEFAULT_INPUT, output_path=DEFAULT_OUTPUT):
    df = pd.read_csv(csv_path)
    required = {"visit_id", "department", "waiting_minutes"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    if df.empty:
        raise ValueError("CSV contains no records.")
    if df["waiting_minutes"].isna().any() or (df["waiting_minutes"] < 0).any():
        raise ValueError("waiting_minutes must contain non-negative numeric values.")
    doc = Document()
    doc.add_heading("Synthetic OPD Waiting-Time Summary", 0)
    doc.add_paragraph("Demonstration only. Data are synthetic and do not represent a real hospital.")
    doc.add_paragraph(f"Records analysed: {len(df)}")
    doc.add_paragraph(f"Mean waiting time: {df['waiting_minutes'].mean():.1f} minutes")
    doc.add_paragraph(f"Median waiting time: {df['waiting_minutes'].median():.1f} minutes")
    doc.add_heading("Department summary", level=1)
    summary = df.groupby("department")["waiting_minutes"].agg(["count", "mean", "median"])
    for department, row in summary.iterrows():
        doc.add_paragraph(
            f"{department}: {int(row['count'])} visits; "
            f"mean {row['mean']:.1f} min; median {row['median']:.1f} min"
        )
    doc.add_heading("Interpretation note", level=1)
    doc.add_paragraph("Small synthetic samples are illustrative only. Do not infer service quality, causation or targets from this dataset.")
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    return output_path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(f"Created {build_report(args.input, args.output)}")

if __name__ == "__main__":
    main()
