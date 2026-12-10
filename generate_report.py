from pathlib import Path
import pandas as pd
from docx import Document

base=Path(__file__).parent
csv_path=base/"sample_data"/"synthetic_wait_times.csv"
df=pd.read_csv(csv_path)
doc=Document()
doc.add_heading("Synthetic OPD Waiting-Time Summary",0)
doc.add_paragraph("Demonstration report only. Data are synthetic and do not represent a real hospital.")
doc.add_paragraph(f"Records analysed: {len(df)}")
doc.add_paragraph(f"Mean waiting time: {df['waiting_minutes'].mean():.1f} minutes")
doc.add_paragraph(f"Median waiting time: {df['waiting_minutes'].median():.1f} minutes")
doc.add_heading("Department summary",level=1)
for dept, group in df.groupby("department"):
    doc.add_paragraph(f"{dept}: {group['waiting_minutes'].mean():.1f} minute mean across {len(group)} records")
out=base/"sample_report.docx"
doc.save(out)
print(f"Created {out}")
