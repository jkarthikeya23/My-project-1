-- Assumes a normalized jobs table with the columns below.
-- Posting volume by role
SELECT job_title, COUNT(*) AS posting_count FROM jobs GROUP BY job_title ORDER BY posting_count DESC;

-- Average midpoint salary by role (adapt median syntax for your database)
SELECT job_title, AVG((min_salary_lpa + max_salary_lpa) / 2.0) AS avg_salary_lpa
FROM jobs WHERE min_salary_lpa IS NOT NULL AND max_salary_lpa IS NOT NULL
GROUP BY job_title ORDER BY avg_salary_lpa DESC;

-- Posting volume by location
SELECT location, COUNT(*) AS posting_count FROM jobs GROUP BY location ORDER BY posting_count DESC;

-- Suggested production schema: jobs(job_id, job_title, company, location, ...)
-- and job_skills(job_id, skill_name), one row per job/skill pair.
