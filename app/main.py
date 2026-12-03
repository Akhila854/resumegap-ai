
import logging

from fastapi import FastAPI, HTTPException, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.schemas import (
    ResumeAnalysisRequest,
    ResumeAnalysisResponse,
)
from app.analyzer import (
    compare_skills,
    categorize_job_description,
)
from app.ai_service import improve_resume_bullets


logger = logging.getLogger(__name__)

# Identify clients by their IP address.
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="ResumeGap AI",
    description="Evidence-based resume and job description analyzer",
    version="0.4.0",
)

# Register the rate limiter.
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ResumeGap AI",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/analyze",
    response_model=ResumeAnalysisResponse,
)
@limiter.limit("5/minute")
def analyze_resume(
    request: Request,
    analysis_request: ResumeAnalysisRequest,
):
    try:
        # Step 1: Compare resume skills with job requirements.
        skill_results = compare_skills(
            analysis_request.resume_text,
            analysis_request.job_description,
        )

        # Step 2: Categorize job description requirements.
        job_categories = categorize_job_description(
            analysis_request.job_description,
        )

        # Step 3: Improve existing resume bullet points.
        improved_bullets = improve_resume_bullets(
            analysis_request.resume_text,
        )

        # Step 4: Return all three sections.
        return {
            "matching_skills": skill_results["matching_skills"],
            "missing_skills": skill_results["missing_skills"],
            "improved_bullets": improved_bullets,

            "required_skills": job_categories["required_skills"],
            "preferred_skills": job_categories["preferred_skills"],
            "responsibilities": job_categories["responsibilities"],
            "qualifications": job_categories["qualifications"],
        }

    except Exception:
        logger.exception("Resume analysis failed")
        raise HTTPException(
            status_code=502,
            detail="Resume analysis failed. Check backend logs.",
        )
