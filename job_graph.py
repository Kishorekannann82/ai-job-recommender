from typing import TypedDict, List

from langgraph.graph import StateGraph, END

from agents.search_agent import search_jobs
from agents.scraper_agent import scrape_job_page
from agents.ai_analyst_agent import analyze_job
from agents.scoring_agent import score_job


# ---------------- STATE ----------------
class JobState(TypedDict):
    job_role: str
    user_skills: str
    jobs: List[dict]
    analyzed_jobs: List[dict]


# ---------------- GRAPH NODES ----------------
def search_node(state: JobState) -> JobState:
    jobs = search_jobs(state["job_role"])
    return {**state, "jobs": jobs}


def scrape_analyze_score_node(state: JobState) -> JobState:
    analyzed = []

    for job in state["jobs"]:
        page_text = scrape_job_page(job["link"])
        if not page_text:
            continue

        analysis = analyze_job(page_text)

        # Extract skills line from AI output
        skills_line = ""
        for line in analysis.split("\n"):
            if line.lower().startswith("skills"):
                skills_line = line.replace("Skills:", "").strip()

        score = score_job(state.get("user_skills", ""), skills_line)

        analyzed.append({
            "title": job["title"],
            "link": job["link"],
            "analysis": analysis,
            "skills": skills_line,
            "score": score
        })

    # Sort jobs by relevance score
    analyzed.sort(key=lambda x: x["score"], reverse=True)

    return {**state, "analyzed_jobs": analyzed}


# ---------------- BUILD GRAPH ----------------
def build_graph():
    graph = StateGraph(JobState)

    graph.add_node("search", search_node)
    graph.add_node("scrape_analyze_score", scrape_analyze_score_node)

    graph.set_entry_point("search")
    graph.add_edge("search", "scrape_analyze_score")
    graph.add_edge("scrape_analyze_score", END)

    return graph.compile()
