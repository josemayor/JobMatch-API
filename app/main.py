from fastapi import FastAPI

from app.models import JobMatchResponse, JobRequest

app = FastAPI(
    title="JobMatch API",
    version="0.1.0",
    description="Simple job matching service",
)


@app.get("/")
def read_root():
    return {"message": "Welcome to JobMatch API!"}


@app.post("/analyze")
def analyze_jobs(job_request: JobRequest) -> JobMatchResponse:

    myJobMatchResponse = JobMatchResponse(
        job_title=job_request.job_title,
        match_score=0.0,
        matched_skills=[],
        missing_skills=[]
    )

    return myJobMatchResponse


