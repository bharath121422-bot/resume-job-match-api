# Resume Job Match API

A FastAPI service that scores how well a resume matches a job description. It combines
TF-IDF cosine similarity with a skill-gap analysis, so you get a match percentage, the
skills that matched and the skills the job asks for that the resume is missing.

## Stack
Python, FastAPI, Pydantic, scikit-learn (TF-IDF), Redis (optional response cache), Docker, pytest.

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Set `REDIS_URL` (for example `redis://localhost:6379/0`) to enable caching of results for one hour.

## API
`POST /match`
```json
{"resume_text": "Python developer with FastAPI, PostgreSQL and Docker ...",
 "job_description": "Looking for Python, FastAPI, Kafka and Docker ..."}
```
Response:
```json
{"match_percent": 58.3, "skill_match_percent": 75.0, "text_similarity": 0.31,
 "matched_skills": ["docker", "fastapi", "python"], "missing_skills": ["kafka"]}
```
`GET /health` returns `{"status": "ok"}`.

## Tests
```bash
pytest
```

## Docker
```bash
docker build -t resume-job-match-api .
docker run -p 8000:8000 resume-job-match-api
```

## Scoring
`match_percent = 100 * (0.6 * skill_overlap + 0.4 * tfidf_cosine_similarity)`.
