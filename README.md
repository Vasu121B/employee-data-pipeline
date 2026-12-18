# Employee data cleaning

Personal project. The employee data is made up, I generated it myself.

I wanted practice with a file that is not already clean, so the raw
file has duplicates, missing values, dates in five formats, department
names written in mixed case, status typos like "Actve", and some
salaries stored as text.

`clean_data.py` trims spaces, fixes the department and status spellings,
puts dates in YYYY-MM-DD form, and drops exact duplicates. Rows with no
name, department or start date are dropped too. Missing salary stays
missing. I did not want to invent a number.

5,150 rows went in. 4,345 stayed. 76 were duplicates and 729 were
missing a required field.

After that `load_db.py` puts the clean rows in SQLite. There were still
33 repeated ids with small differences, so the database has 4,312 rows.
`analysis.sql` has six queries, for example median salary by department
and hires per year. Results are in `findings.md`.

Run it:

    python3 generate_data.py
    python3 clean_data.py
    python3 load_db.py
    python3 run_analysis.py

You need pandas, numpy and matplotlib. SQLite comes with Python.
