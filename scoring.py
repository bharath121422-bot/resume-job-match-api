import re
from typing import Dict, List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "django", "fastapi", "flask", "drf", "sqlalchemy", "celery",
    "redis", "postgresql", "mysql", "mongodb", "docker", "kubernetes", "git",
    "rest", "microservices", "jwt", "aws", "kafka", "rabbitmq", "pytest",
    "graphql", "linux", "ci/cd", "airflow", "pandas", "numpy",
]


def extract_skills(text: str) -> List[str]:
    lowered = text.lower()
    found = []
    for skill in SKILLS:
        if re.search(r"(?<![a-z])" + re.escape(skill) + r"(?![a-z])", lowered):
            found.append(skill)
    return found


def similarity(resume: str, job: str) -> float:
    vectors = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
    return float(cosine_similarity(vectors[0], vectors[1])[0][0])


def score(resume: str, job: str) -> Dict:
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    skill_ratio = len(matched) / len(job_skills) if job_skills else 0.0
    text_sim = similarity(resume, job)
    overall = round(100 * (0.6 * skill_ratio + 0.4 * text_sim), 1)
    return {
        "match_percent": overall,
        "skill_match_percent": round(100 * skill_ratio, 1),
        "text_similarity": round(text_sim, 3),
        "matched_skills": matched,
        "missing_skills": missing,
    }
