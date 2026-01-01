def score_job(user_skills: str, extracted_skills: str) -> int:
    """
    Simple skill match scoring (0–100)
    """
    if not user_skills or not extracted_skills:
        return 0

    user = set(s.strip().lower() for s in user_skills.split(","))
    job = set(s.strip().lower() for s in extracted_skills.split(","))

    if not job:
        return 0

    match_count = len(user.intersection(job))
    score = int((match_count / len(job)) * 100)

    return score
