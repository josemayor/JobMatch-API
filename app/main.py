from fastapi import FastAPI

from app.models import JobMatchResponse, JobRequest
from app.services import calculate_match

app = FastAPI(
    title="JobMatch API",
    version="0.1.0",
    description="Simple job matching service",
)


@app.get("/")
def read_root():
    return {"message": "Welcome to JobMatch API!"}


CANDIDATE_SKILLS = ["Python", "FastAPI", "Pydantic", "PostgreSQL", "LangGraph"]


@app.post("/analyze")
def analyze_jobs(job_request: JobRequest) -> JobMatchResponse:

    score, matched, missing = calculate_match(
        required_skills=job_request.required_skills,
        candidate_skills=CANDIDATE_SKILLS
    )

    return JobMatchResponse(
        job_title=job_request.job_title,
        match_score=score,
        matched_skills=matched,
        missing_skills=missing
    )

