from .models import SkillRule

def calculate_weighted_score(resume_skills, job_skills):
    resume_skills = resume_skills or []
    job_skills = job_skills or []

    resume_skills = [s.lower() for s in resume_skills]
    job_skills = [s.lower() for s in job_skills]

    rules = SkillRule.objects.filter(skill_name__in=job_skills)

    total_weight = sum(rule.weight for rule in rules)
    if total_weight == 0:
        return 0

    score = 0

    for rule in rules:
        if rule.skill_name in resume_skills:
            score += rule.weight
        elif rule.is_mandatory:
            return 0

    return round((score / total_weight) * 100, 2)
