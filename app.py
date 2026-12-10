"""Streamlit dashboard for JobMarket Intelligence."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src.analytics import salary_by_role, skill_gap_report, summarize_jobs, top_skills
from src.pipeline import clean_jobs, load_jobs

st.set_page_config(page_title="JobMarket Intelligence", page_icon="📊", layout="wide")
st.title("📊 JobMarket Intelligence")
st.caption("Explore job-market patterns and turn skill demand into a learning plan.")
upload = st.sidebar.file_uploader("Upload job postings CSV", type=["csv"])
try:
    jobs = clean_jobs(pd.read_csv(upload)) if upload else load_jobs(Path(__file__).parent / "data" / "sample_jobs.csv")
except Exception as exc:
    st.error(f"Could not load dataset: {exc}")
    st.stop()
if jobs.empty:
    st.warning("No valid postings found. Check the required CSV columns and values.")
    st.stop()
st.sidebar.success(f"Loaded {len(jobs)} valid postings")
role = st.sidebar.selectbox("Role", ["All"] + sorted(jobs.job_title.unique().tolist()))
location = st.sidebar.selectbox("Location", ["All"] + sorted(jobs.location.unique().tolist()))
filtered = jobs.copy()
if role != "All": filtered = filtered[filtered.job_title == role]
if location != "All": filtered = filtered[filtered.location == location]
m = summarize_jobs(filtered)
a,b,c,d = st.columns(4)
a.metric("Job postings", f"{m['total_jobs']:,}")
b.metric("Companies", f"{m['companies']:,}")
c.metric("Locations", f"{m['locations']:,}")
d.metric("Median salary", f"{m['median_salary_lpa']:.1f} LPA")
left,right = st.columns(2)
with left:
    st.subheader("Most requested skills")
    s = top_skills(filtered)
    if not s.empty: st.plotly_chart(px.bar(s, x="job_count", y="skill", orientation="h"), use_container_width=True)
with right:
    st.subheader("Salary by role")
    sal = salary_by_role(filtered)
    if not sal.empty: st.plotly_chart(px.bar(sal, x="job_title", y="median_salary_lpa"), use_container_width=True)
    else: st.info("No salary values for this selection.")
st.subheader("Hiring locations")
loc = filtered.groupby("location", as_index=False).size().rename(columns={"size":"job_count"})
st.plotly_chart(px.bar(loc, x="location", y="job_count"), use_container_width=True)
st.subheader("Your skill-gap report")
raw = st.text_input("Current skills (comma-separated)", placeholder="Python, SQL, Excel, Power BI")
gap = skill_gap_report(filtered, [x.strip() for x in raw.split(",") if x.strip()])
if not gap.empty:
    st.dataframe(gap, use_container_width=True, hide_index=True)
    st.download_button("Download skill-gap CSV", gap.to_csv(index=False).encode("utf-8"), "skill_gap_report.csv", "text/csv")
with st.expander("View cleaned postings"):
    st.dataframe(filtered.drop(columns=["skills_list"], errors="ignore"), use_container_width=True, hide_index=True)
st.caption("Demo uses fictional sample postings. Salary figures are illustrative, not guarantees.")
