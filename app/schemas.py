from pydantic import BaseModel, Field



class ResumeAnalysisRequest(BaseModel):
    resume_text: str = Field(
        ...,
        min_length=50,
        max_length=12000,
        description="The candidate's resume text",
    )

    job_description: str = Field(
        ...,
        min_length=50,
        max_length=15000,
        description="The target job description",
    )



class ImprovedBullet(BaseModel):
    original_text: str
    improved_text: str
    evidence: str



class ResumeAnalysisResponse(BaseModel):
    matching_skills: list[str]
    missing_skills: list[str]
    improved_bullets: list[ImprovedBullet]

    required_skills: list[str] = Field(default_factory=list)
    preferred_skills: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)
    qualifications: list[str] = Field(default_factory=list)
