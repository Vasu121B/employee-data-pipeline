"""Build a simple HTML dashboard from the cleaned employee data.

Reads data/clean_employees.csv (output of clean_data.py) and writes
dashboard.html with headcount by department, average salary by
department, and hires per year. No extra libraries needed.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

SRC = Path("data/clean_employees.csv")
OUT = Path("dashboard.html")

rows = list(csv.DictReader(SRC.open(newline="", encoding="utf-8")))
dept = Counter(r["department"] for r in rows)
salary = defaultdict(list)
for r in rows:
    try:
        salary[r["department"]].append(float(r["salary"]))
    except (ValueError, TypeError):
        pass
avg = {d: round(sum(v) / len(v)) for d, v in salary.items() if v}
years = Counter(r["start_date"][:4] for r in rows if r.get("start_date"))

def table(title, data):
    body = "".join(f"<tr><td>{k}</td><td>{v:,}</td></tr>" for k, v in sorted(data.items()))
    return f"<h2>{title}</h2><table>{body}</table>"

html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Employee dashboard</title>
<style>body{{font-family:sans-serif;margin:2rem}}table{{border-collapse:collapse;margin-bottom:2rem}}
td{{border:1px solid #ccc;padding:4px 12px}}</style></head><body>
<h1>Employee dashboard</h1>
<p>{len(rows):,} employees after cleaning.</p>
{table("Headcount by department", dept)}
{table("Average salary by department", avg)}
{table("Hires per year", years)}
</body></html>"""
OUT.write_text(html, encoding="utf-8")
print(f"Wrote {OUT} from {len(rows)} rows")
