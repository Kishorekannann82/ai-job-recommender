from ddgs import DDGS

def search_jobs(job_role, max_results=10):
    """
    Search ONLY company career pages (avoid aggregators)
    """
    job_links = []

    include_keywords = ["careers", "careers/", "jobs/", "join-us", "work-with-us"]
    exclude_domains = [
        "indeed.com",
        "glassdoor.com",
        "ziprecruiter.com",
        "talent.com",
        "monster.com",
        "naukri.com",
        "linkedin.com",
        "shine.com"
    ]

    with DDGS() as ddgs:
        results = ddgs.text(
            f"{job_role} site:careers OR site:jobs",
            max_results=max_results
        )

        for r in results:
            link = r.get("href", "").lower()

            if any(domain in link for domain in exclude_domains):
                continue

            if any(keyword in link for keyword in include_keywords):
                job_links.append({
                    "title": r.get("title"),
                    "link": r.get("href")
                })

    return job_links
