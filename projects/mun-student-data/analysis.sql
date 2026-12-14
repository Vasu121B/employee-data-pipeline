-- Enrolment by faculty and term
SELECT faculty, term, COUNT(*) AS students
FROM enrolment GROUP BY faculty, term ORDER BY faculty, term;

-- Average grade by program (missing grades ignored, not treated as zero)
SELECT program, ROUND(AVG(grade), 1) AS avg_grade, COUNT(grade) AS graded
FROM enrolment GROUP BY program ORDER BY avg_grade DESC;

-- Students with missing grades, by term (follow-up list size)
SELECT term, COUNT(*) AS missing_grades
FROM enrolment WHERE grade IS NULL GROUP BY term;

-- Credit load: how many students take 3 vs 6 credits
SELECT credits, COUNT(*) AS students FROM enrolment GROUP BY credits;
