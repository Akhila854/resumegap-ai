from app.ai_service import improve_resume_bullets


def test_improve_resume_bullets_returns_list():
    resume = """
    Built a ticket classification application using Python.
    Created REST APIs using FastAPI.
    """

    result = improve_resume_bullets(resume)

    assert isinstance(result, list)

    for bullet in result:
        assert bullet["original_text"]
        assert bullet["improved_text"]
        assert bullet["evidence"].startswith("R")