import streamlit as st
from job_graph import build_graph

# ---------------- STREAMLIT CONFIG ----------------
st.set_page_config(page_title="GenAI Job Hunter", layout="wide")

st.title("🔍 GenAI Job Hunter – Ranked Job Search")
st.write(
    """
    **Pipeline:**  
    Search Agent → Scraper Agent → AI Analyst (LangChain) → Scoring Agent → Ranked Output
    """
)

# ---------------- USER INPUT ----------------
job_role = st.text_input(
    "Enter Job Role",
    placeholder="AI ML Engineer / Backend Developer"
)

user_skills = st.text_input(
    "Enter Your Skills (comma separated)",
    placeholder="Python, Machine Learning, SQL, LangChain"
)

# ---------------- MAIN FLOW ----------------
if st.button("Search Jobs"):
    if job_role.strip() == "":
        st.warning("Please enter a job role")
    else:
        st.info("🚀 Running multi-agent LangGraph pipeline...")

        graph = build_graph()

        result = graph.invoke({
            "job_role": job_role,
            "user_skills": user_skills,
            "jobs": [],
            "analyzed_jobs": []
        })

        analyzed_jobs = result.get("analyzed_jobs", [])

        if not analyzed_jobs:
            st.error("No suitable jobs found")
        else:
            st.success(f"Found {len(analyzed_jobs)} ranked job opportunities")

            for idx, job in enumerate(analyzed_jobs, start=1):
                st.subheader(f"{idx}. {job['title']}")
                st.write(job["link"])

                st.markdown(f"### 🎯 Match Score: **{job['score']}%**")
                st.markdown("### 🤖 AI Analysis")
                st.text(job["analysis"])

                st.markdown("---")
