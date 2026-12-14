"""Write dashboard.html from the clean enrolment data."""
import pandas as pd

df = pd.read_csv("data/enrolment_clean.csv")
def table(title, s):
    rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in s.items())
    return f"<h2>{title}</h2><table>{rows}</table>"

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Enrolment dashboard</title>
<style>body{{font-family:sans-serif;margin:2rem}}table{{border-collapse:collapse;margin-bottom:2rem}}
td{{border:1px solid #ccc;padding:4px 12px}}</style></head><body>
<h1>Sample enrolment dashboard</h1>
<p>{len(df):,} clean records. Sample data, not real students.</p>
{table("Students by program", df["program"].value_counts().to_dict())}
{table("Students by term", df["term"].value_counts().to_dict())}
{table("Average grade by program", df.groupby("program")["grade"].mean().round(1).to_dict())}
{table("Missing grades by term", df[df["grade"].isna()]["term"].value_counts().to_dict())}
</body></html>"""
open("dashboard.html", "w").write(html)
print("Wrote dashboard.html")
