from app.analyzer import compare_skills, extract_skills


def test_extract_skills():
    text = "I have experience with Python, FastAPI and Docker."

    result = extract_skills(text)

    assert "python" in result
    assert "fastapi" in result
    assert "docker" in result


def test_compare_skills():
    resume = "Python, FastAPI and Docker"
    job = "Python, FastAPI, Docker and AWS"

    result = compare_skills(resume, job)

    assert result["matching_skills"] == [
        "docker",
        "fastapi",
        "python",
    ]

    assert result["missing_skills"] == ["aws"]


def test_skill_matching_is_case_insensitive():
    resume = "PYTHON and FASTAPI"
    job = "Python and FastAPI"

    result = compare_skills(resume, job)

    assert result["missing_skills"] == []


def test_extracts_ai_ml_skill_variations():
    text = """
    Experience with ML, NLP, GenAI, RAG,
    Computer Vision, FastAPI and Docker.
    """

    skills = extract_skills(text)

    assert "machine learning" in skills
    assert "natural language processing" in skills
    assert "generative ai" in skills
    assert "retrieval-augmented generation" in skills
    assert "computer vision" in skills
    assert "fastapi" in skills
    assert "docker" in skills


def test_recognizes_retrieval_augmented_generation_variations():
    text = """
    Built applications using Retrieval-Augmented Generation.
    """

    skills = extract_skills(text)

    assert "retrieval-augmented generation" in skills


def test_does_not_match_partial_skill_words():
    text = "I enjoy programming and working with databases."

    skills = extract_skills(text)

    assert "python" not in skills
    assert "sql" not in skills
