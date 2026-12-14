"""Clean the sample enrolment file and log every fix."""
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/enrolment_raw.csv", dtype=str)
log = [f"Raw rows: {len(df)}"]

before = len(df)
df = df.drop_duplicates()
log.append(f"Exact duplicates removed: {before - len(df)}")

df["program"] = df["program"].str.strip().str.title()
df["credits"] = df["credits"].replace({"three": "3"}).astype(float)
df["grade"] = pd.to_numeric(df["grade"], errors="coerce")
log.append(f"Missing grades kept as blank: {df['grade'].isna().sum()}")
df["start_date"] = pd.to_datetime(df["start_date"], format="mixed").dt.date

before = len(df)
df = df.dropna(subset=["student_id", "program", "term"])
log.append(f"Rows dropped for missing key fields: {before - len(df)}")
log.append(f"Clean rows: {len(df)}")

Path("data").mkdir(exist_ok=True)
df.to_csv("data/enrolment_clean.csv", index=False)
Path("data/cleaning_log.txt").write_text("\n".join(log) + "\n")
print("\n".join(log))
