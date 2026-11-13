from pydantic import BaseModel, Field


class JobRequest(BaseModel):
    job_title: str = Field(min_length=3)
    required_skills: list[str] = Field(min_length=1)


class JobMatchResponse(BaseModel):
    job_title: str = Field(min_length=3)
    match_score: float = Field(ge=0, le=100)
    matched_skills: list[str] = Field(min_length=0)
    missing_skills: list[str] = Field(min_length=0)

