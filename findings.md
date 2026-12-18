# Findings

From `analysis.sql` on `data/employees.db`. The data is made up (see README).

Sales is the biggest department (946 people), then Finance (761) and
Human Resources (728). Marketing is smallest at 477.

Average salary is close across departments, roughly $75,900 to $78,600.
Engineering has the highest average. Marketing has the lowest.

Hires per year stay around 370 to 420 from 2015 to 2025. No big jump
in any year, which makes sense because I generated the dates evenly.

205 rows have Unknown status. Sales has the most of those (44).

The full query results, including the top 5 paid people in each
department, come out when you run `run_analysis.py`.
