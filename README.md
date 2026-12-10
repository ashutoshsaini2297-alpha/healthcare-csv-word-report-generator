# Healthcare CSV-to-Word Report Generator

**Course:** Prompt Engineering, AI & ML | MBA Healthcare, Chitkara Business School | Supplementary  
**Author:** Ashutosh Saini

## Objective
Demonstrate a reproducible Python workflow that converts a small synthetic OPD waiting-time CSV into a formatted Word report.

## Contents
- `generate_report.py`: validates required columns and non-negative waiting times, calculates mean/median and department summaries, and generates a DOCX.
- `sample_data/synthetic_wait_times.csv`: six fictional records.
- `tests/test_report.py`: checks dataset structure, report generation and invalid input handling.

## Run
```bash
python -m pip install -r requirements.txt
python generate_report.py
```
The output is `sample_report.docx`. Run tests with `python -m pytest`.

## Interpretation
Six records are intentionally a tiny teaching dataset. The output is a software demonstration, not a representative hospital performance analysis. Do not infer department quality, causation or operational targets from it.

## Data and safety
All records are synthetic. Never use identifiable patient data in this exercise.
