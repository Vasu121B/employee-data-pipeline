# MUN student data project

Personal project by Vasu Bhatia, 4th-year BSc Data Science student at
Memorial University of Newfoundland. Built to practise the kind of data
work a university office does: cleaning enrolment records, checking them
for errors, and reporting simple numbers a department can use.

The data here is sample data I generated myself. It is not real MUN
student data and contains no real student information.

## What it does
1. `generate_sample_data.py` makes a messy sample enrolment file:
   duplicate rows, mixed-case program names, three date formats,
   missing grades, and credit hours typed as text.
2. `clean_enrolment.py` cleans it with Python and Pandas and writes
   `data/enrolment_clean.csv`, with a short log of every fix.
3. `load_db.py` loads the clean file into SQLite (`data/enrolment.db`).
4. `analysis.sql` answers office-style questions in SQL: enrolment by
   faculty and term, average grade by program, students with missing
   grades, credit load per student.
5. `dashboard.py` writes `dashboard.html` with the headline tables.
6. `report.md` explains the findings in plain words.
7. `tests/test_cleaning.py` checks the cleaning rules.

## Run it
    python3 generate_sample_data.py
    python3 clean_enrolment.py
    python3 load_db.py
    python3 dashboard.py

## Tools
Python, Pandas, SQL, SQLite, Excel-style reporting.
