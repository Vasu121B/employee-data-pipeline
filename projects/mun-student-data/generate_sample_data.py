"""Make a messy sample enrolment file. Sample data only, no real students."""
import csv, random
from pathlib import Path
random.seed(42)
programs = ["Data Science", "Computer Science", "Statistics", "Biology", "Psychology", "Business"]
faculties = {"Data Science":"Science","Computer Science":"Science","Statistics":"Science",
             "Biology":"Science","Psychology":"Science","Business":"Business"}
terms = ["Fall 2025", "Winter 2026", "Spring 2026", "Fall 2026"]
rows = []
for i in range(1, 3001):
    p = random.choice(programs)
    name = p.upper() if i % 7 == 0 else p.lower() if i % 5 == 0 else p
    grade = "" if i % 11 == 0 else str(round(random.gauss(72, 12), 1))
    credits = random.choice(["3", "3.0", "three", "6"])
    d = random.choice([f"2026-01-{random.randint(1,28):02d}",
                       f"01/{random.randint(1,28):02d}/2026",
                       f"{random.randint(1,28)} Jan 2026"])
    rows.append([i, f"Student {i}", name, faculties[p], random.choice(terms), credits, grade, d])
rows += rows[:60]  # exact duplicates, on purpose
Path("data").mkdir(exist_ok=True)
with open("data/enrolment_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["student_id","student_name","program","faculty","term","credits","grade","start_date"])
    w.writerows(rows)
print(f"Wrote {len(rows)} raw rows")
