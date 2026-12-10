from fastapi.testclient import TestClient

from main import app
from scoring import extract_skills, score

RESUME = "Python backend developer with Django, FastAPI, PostgreSQL, Redis, Celery and Docker experience."
JOB = "Looking for a Python developer skilled in FastAPI, PostgreSQL, Kafka and Docker."


def test_extract_skills():
    assert {"python", "fastapi", "docker"} <= set(extract_skills(RESUME))


def test_score_reports_gaps():
    result = score(RESUME, JOB)
    assert "kafka" in result["missing_skills"]
    assert "fastapi" in result["matched_skills"]
    assert 0 < result["match_percent"] <= 100


def test_match_endpoint():
    client = TestClient(app)
    response = client.post("/match", json={"resume_text": RESUME, "job_description": JOB})
    assert response.status_code == 200
    assert response.json()["skill_match_percent"] > 0


def test_match_validation():
    client = TestClient(app)
    assert client.post("/match", json={"resume_text": "x", "job_description": "y"}).status_code == 422
