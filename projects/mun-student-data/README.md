# MUN student data project

I'm Vasu, a 4th-year Data Science student at MUN. I made this to practise
the kind of data work a university office does.

The data is sample data I generated. It's not real student data.

What I did:
- `generate_sample_data.py` makes a messy enrolment file. Duplicates,
  program names in mixed case, dates in three formats, missing grades,
  credits typed as words like "three".
- `clean_enrolment.py` cleans it and writes a log of what it fixed.
- `load_db.py` puts the clean data in SQLite.
- `analysis.sql` has the questions I answered: students by faculty and
  term, average grade by program, missing grades by term.
- `dashboard.py` makes a simple dashboard page from the clean data.
- `report.md` is what I found, in plain words.

Run it:
    python3 generate_sample_data.py
    python3 clean_enrolment.py
    python3 load_db.py
    python3 dashboard.py
