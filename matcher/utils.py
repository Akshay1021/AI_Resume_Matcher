import re
from .skills import SKILLS
#from .matching import calculate_match_score
from .weighted_matching import calculate_weighted_score
from .models import MatchResult

def extract_skills_from_text(text):
    if not text:
        return []

    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)

    found_skills = set()

    for skill in SKILLS:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found_skills.add(skill)

    return list(found_skills)


def generate_match(resume, job):
    if not resume.extracted_skills or not job.required_skills:
        return

    score = calculate_weighted_score(
        resume.extracted_skills,
        job.required_skills
    )

    MatchResult.objects.update_or_create(
        resume=resume,
        job=job,
        defaults={'score': score}
    )