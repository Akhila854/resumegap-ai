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


def test_detects_software_engineering_skills():
    text = """
    Python, React, PostgreSQL, Docker,
    Kubernetes, REST API and GitHub Actions.
    """

    skills = extract_skills(text)

    assert "python" in skills
    assert "react" in skills
    assert "postgresql" in skills
    assert "docker" in skills
    assert "kubernetes" in skills
    assert "rest api" in skills
    assert "github actions" in skills


def test_detects_missing_software_engineering_skills():
    resume = "Python and FastAPI experience."
    job_description = """
    Python, FastAPI, Docker, Kubernetes,
    PostgreSQL and React.
    """

    result = compare_skills(resume, job_description)

    assert "python" in result["matching_skills"]
    assert "fastapi" in result["matching_skills"]

    assert "docker" in result["missing_skills"]
    assert "kubernetes" in result["missing_skills"]
    assert "postgresql" in result["missing_skills"]
    assert "react" in result["missing_skills"]


def test_ignores_unrelated_sales_requirements():
    job_description = """
    Enterprise sales, outbound prospecting,
    pipeline generation and stakeholder mapping.
    """

    skills = extract_skills(job_description)

    assert skills == []