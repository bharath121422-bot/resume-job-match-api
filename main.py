import hashlib
import json
import os

from fastapi import FastAPI
from pydantic import BaseModel, Field

from scoring import score

app = FastAPI(title="Resume Job Match API", version="1.0.0")

_redis = None
if os.getenv("REDIS_URL"):
    import redis

    _redis = redis.Redis.from_url(os.environ["REDIS_URL"], decode_responses=True)


class MatchRequest(BaseModel):
    resume_text: str = Field(min_length=20)
    job_description: str = Field(min_length=20)


class MatchResponse(BaseModel):
    match_percent: float
    skill_match_percent: float
    text_similarity: float
    matched_skills: list[str]
    missing_skills: list[str]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/match", response_model=MatchResponse)
def match(req: MatchRequest):
    key = "match:" + hashlib.sha256((req.resume_text + "||" + req.job_description).encode()).hexdigest()
    if _redis is not None:
        cached = _redis.get(key)
        if cached:
            return json.loads(cached)
    result = score(req.resume_text, req.job_description)
    if _redis is not None:
        _redis.setex(key, 3600, json.dumps(result))
    return result
