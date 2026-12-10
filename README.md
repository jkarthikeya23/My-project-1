# JobMarket Intelligence

An end-to-end job-market analytics portfolio project. Explore hiring patterns, requested skills, locations and advertised salary ranges, then generate a personal skill-gap report.

## Features
- Upload a CSV or use the included fictional sample dataset.
- Clean and validate data with Pandas.
- Filter job postings by role and location.
- Explore skill demand, hiring locations and salary ranges.
- Compare your skills with those requested in postings and export a gap report.
- Automated tests with pytest and GitHub Actions; Docker support.

## Stack
Python 3.11+, Pandas, Streamlit, Plotly, SQL, pytest, GitHub Actions, Docker.

## Run locally (Windows)
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Then open the local URL printed by Streamlit.

## CSV schema
Required columns: `job_title, company, location, skills, min_salary_lpa, max_salary_lpa, experience_years, employment_type, posted_date`. Skills should be comma-, semicolon- or pipe-separated. Dates should be parseable by Pandas.

## Repository layout
```
app.py
data/sample_jobs.csv
src/pipeline.py
src/analytics.py
sql/analytics.sql
tests/test_pipeline.py
.github/workflows/ci.yml
Dockerfile
requirements.txt
```

## Tests
```bash
pytest -q
```

## Data integrity and limitations
The included sample records are fictional and intended only to demonstrate the workflow. Salary figures are illustrative, not market guarantees. This project does not scrape job boards or claim to provide live vacancies. For real-world use, connect only to authorized APIs or datasets and record source, collection date and license.

## Next steps
1. Add PostgreSQL persistence and a normalized `job_skills` table.
2. Add scheduled ingestion from a permitted source.
3. Deploy the dashboard and document data freshness.
4. Add forecasting only after collecting a sufficiently large, representative dataset.

## Resume talking points
Demonstrates data ingestion, validation, feature engineering, SQL analysis, dashboard development, exportable reporting, automated testing and containerization.
