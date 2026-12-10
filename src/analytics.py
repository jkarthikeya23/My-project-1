"""Reusable summaries for the dashboard."""
import pandas as pd
from src.pipeline import skill_frequency

def summarize_jobs(jobs):
    salary = jobs.salary_mid_lpa.dropna()
    return {"total_jobs": int(len(jobs)), "companies": int(jobs.company.nunique()), "locations": int(jobs.location.nunique()), "median_salary_lpa": round(float(salary.median()), 2) if not salary.empty else 0.0}

def top_skills(jobs, limit=15):
    return skill_frequency(jobs.skills_list).head(limit).rename_axis("skill").reset_index(name="job_count")

def salary_by_role(jobs):
    return (jobs.dropna(subset=["salary_mid_lpa"]).groupby("job_title", as_index=False).salary_mid_lpa.median().rename(columns={"salary_mid_lpa":"median_salary_lpa"}).sort_values("median_salary_lpa", ascending=False))

def skill_gap_report(jobs, candidate_skills):
    counts = skill_frequency(jobs.skills_list)
    report = pd.DataFrame({"skill": counts.index, "job_count": counts.values})
    owned = {s.casefold() for s in candidate_skills}
    report["already_have"] = report.skill.str.casefold().isin(owned)
    report["priority"] = report.job_count.rank(method="dense", ascending=False).astype(int)
    return report.sort_values(["already_have", "job_count"], ascending=[True, False]).reset_index(drop=True)
