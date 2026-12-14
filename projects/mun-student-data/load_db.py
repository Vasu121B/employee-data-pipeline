"""Load the clean enrolment file into SQLite."""
import sqlite3
import pandas as pd

df = pd.read_csv("data/enrolment_clean.csv")
con = sqlite3.connect("data/enrolment.db")
df.to_sql("enrolment", con, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows into data/enrolment.db")
con.close()
