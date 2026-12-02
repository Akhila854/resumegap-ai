
from fastapi.testclient import TestClient

from app.main import app


def test_analyze_rate_limit():
    client = TestClient(app)

    payload = {
        "resume_text": "A" * 100,
        "job_description": "B" * 100,
    }

    responses = [
        client.post("/analyze", json=payload)
        for _ in range(6)
    ]

    assert responses[5].status_code == 429
