def calculate_match_score(resume_skills, job_skills):
    if not resume_skills or not job_skills:
        return 0

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched_skills = resume_set.intersection(job_set)

    score = (len(matched_skills) / len(job_set)) * 100
    return round(score, 2)