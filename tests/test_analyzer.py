from app.analyzer import compare_skills, extract_skills
from app.analyzer import categorize_job_description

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

def test_categorizes_required_and_preferred_skills():
    job_description = """
    Required: Python, SQL and machine learning.
    Nice to have: Docker and AWS.
    """

    result = categorize_job_description(job_description)

    assert "python" in result["required_skills"]
    assert "sql" in result["required_skills"]
    assert "machine learning" in result["required_skills"]

    assert "docker" in result["preferred_skills"]
    assert "aws" in result["preferred_skills"]


def test_categorizes_responsibilities():
    job_description = """
    You will develop machine learning models.
    Responsible for maintaining data pipelines.
    """

    result = categorize_job_description(job_description)

    assert len(result["responsibilities"]) >= 1


def test_categorizes_qualifications():
    job_description = """
    Bachelor's degree in Computer Science required.
    At least 2 years of experience.
    """

    result = categorize_job_description(job_description)

    assert len(result["qualifications"]) >= 1


def test_returns_empty_categories_for_unrecognized_text():
    result = categorize_job_description(
        "We are looking for a motivated individual."
    )

    assert result == {
        "required_skills": [],
        "preferred_skills": [],
        "responsibilities": [],
        "qualifications": [],
    }