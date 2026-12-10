"""CSV ingestion, validation and cleaning."""
import re
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"job_title", "company", "location", "skills", "min_salary_lpa", "max_salary_lpa", "experience_years", "employment_type", "posted_date"}

def normalize_column(name):
    return re.sub(r"[^a-zA-Z0-9]+", "_", str(name).strip().lower()).strip("_")

def parse_skills(value):
    if pd.isna(value):
        return []
    result, seen = [], set()
    for item in re.split(r"[,;|]", str(value)):
        skill = re.sub(r"\\s+", " ", item).strip()
        if skill and skill.casefold() not in seen:
            result.append(skill)
            seen.add(skill.casefold())
    return result

def clean_jobs(frame):
    data = frame.copy()
    data.columns = [normalize_column(c) for c in data.columns]
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
    for col in ["job_title", "company", "location", "employment_type"]:
        data[col] = data[col].fillna("").astype(str).str.strip()
    data["skills_list"] = data["skills"].apply(parse_skills)
    for col in ["min_salary_lpa", "max_salary_lpa", "experience_years"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data["posted_date"] = pd.to_datetime(data["posted_date"], errors="coerce")
    data = data[data.job_title.ne("") & data.company.ne("") & data.posted_date.notna() & data.experience_years.ge(0)].copy()
    valid_salary = data.min_salary_lpa.isna() | data.max_salary_lpa.isna() | data.max_salary_lpa.ge(data.min_salary_lpa)
    data = data[valid_salary].copy()
    data["salary_mid_lpa"] = data[["min_salary_lpa", "max_salary_lpa"]].mean(axis=1)
    data["skills_count"] = data.skills_list.map(len)
    return data.drop_duplicates(subset=["job_title", "company", "location", "posted_date"]).reset_index(drop=True)

def load_jobs(path):
    return clean_jobs(pd.read_csv(Path(path)))

def skill_frequency(skill_rows):
    counts = {}
    for row in skill_rows:
        unique = {s.casefold(): s for s in row}
        for key, label in unique.items():
            counts[key] = counts.get(key, [label, 0])
            counts[key][1] += 1
    return pd.Series({v[0]: v[1] for v in counts.values()}, dtype="int64").sort_values(ascending=False)
