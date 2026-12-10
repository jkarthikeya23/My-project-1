import pandas as pd
import pytest
from src.pipeline import clean_jobs, parse_skills
from src.analytics import skill_gap_report, summarize_jobs, top_skills

def frame():
    return pd.DataFrame([
        {"job_title":"Data Analyst","company":"A","location":"Chennai","skills":"Python, SQL, python","min_salary_lpa":4,"max_salary_lpa":6,"experience_years":0,"employment_type":"Full-time","posted_date":"2026-01-01"},
        {"job_title":"Data Engineer","company":"B","location":"Bengaluru","skills":"Python; Airflow","min_salary_lpa":6,"max_salary_lpa":8,"experience_years":1,"employment_type":"Full-time","posted_date":"2026-01-02"},
    ])

def test_skill_parser_deduplicates_case_insensitively():
    assert parse_skills("Python, SQL, python") == ["Python", "SQL"]

def test_cleaning_derives_salary_and_skill_count():
    data = clean_jobs(frame())
    assert len(data) == 2
    assert data.loc[0, "salary_mid_lpa"] == 5
    assert data.loc[0, "skills_count"] == 2

def test_missing_columns_raise_error():
    with pytest.raises(ValueError, match="Missing required columns"):
        clean_jobs(pd.DataFrame({"job_title":["Analyst"]}))

def test_analytics_and_gap_report():
    data = clean_jobs(frame())
    assert summarize_jobs(data)["total_jobs"] == 2
    assert top_skills(data).iloc[0]["skill"] == "Python"
    gap = skill_gap_report(data, ["Python"])
    sql = gap[gap.skill.str.casefold() == "sql"].iloc[0]
    assert not bool(sql.already_have)
