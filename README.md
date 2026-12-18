# Employee data cleaning

Personal project using sample employee records.

The raw file is messy on purpose: duplicates, missing values, dates in
five formats, department names in mixed case, status typos like
"Actve", and salaries stored as text.

`clean_data.py` trims spaces, standardises department and status
spellings, puts dates in YYYY-MM-DD form, and removes duplicates and
rows missing a name, department or start date. Missing salaries stay
blank rather than guessed, so salary averages only use real values in
the file.

`load_db.py` loads the clean records into SQLite, keeping one row per
employee ID. `analysis.sql` holds six queries, including median salary
by department and hires per year. `findings.md` lists what each query
checks.

Run it:

    python3 generate_data.py
    python3 clean_data.py
    python3 load_db.py
    python3 run_analysis.py

You need pandas, numpy and matplotlib. SQLite comes with Python.
