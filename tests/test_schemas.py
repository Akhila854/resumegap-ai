
import pytest
from pydantic import ValidationError

from app.schemas import ResumeAnalysisRequest


def test_accepts_valid_request():
    request = ResumeAnalysisRequest(
        resume_text="A" * 100,
        job_description="B" * 100,
    )

    assert len(request.resume_text) == 100


def test_rejects_short_resume():
    with pytest.raises(ValidationError):
        ResumeAnalysisRequest(
            resume_text="Too short",
            job_description="B" * 100,
        )


def test_rejects_oversized_resume():
    with pytest.raises(ValidationError):
        ResumeAnalysisRequest(
            resume_text="A" * 12001,
            job_description="B" * 100,
        )


def test_rejects_oversized_job_description():
    with pytest.raises(ValidationError):
        ResumeAnalysisRequest(
            resume_text="A" * 100,
            job_description="B" * 15001,
        )
