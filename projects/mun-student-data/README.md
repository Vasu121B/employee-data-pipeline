# Student records project

Personal project using sample enrolment records, built around the kind
of record checking a university office does.

The sample file has duplicates, program names in mixed case, dates in
three formats, missing grades, and credits typed as words like
"three".

- `generate_sample_data.py` writes the messy enrolment file.
- `clean_enrolment.py` cleans it and writes a log of what it fixed.
- `load_db.py` puts the clean records in SQLite.
- `analysis.sql` queries records by faculty and term, average grade by
  program, and missing grades by term.
- `dashboard.py` builds a dashboard page from the clean records.
- `report.md` explains the cleaning choices.

Run it:

    python3 generate_sample_data.py
    python3 clean_enrolment.py
    python3 load_db.py
    python3 dashboard.py
