
import re

SKILL_KEYWORDS = [
    # Programming and data
    "python",
    "sql",
    "pandas",
    "numpy",
    "git",

    # Machine learning
    "machine learning",
    "ml",
    "deep learning",
    "scikit-learn",
    "tensorflow",
    "keras",
    "pytorch",

    # AI and NLP
    "natural language processing",
    "nlp",
    "large language models",
    "llm",
    "generative ai",
    "genai",
    "retrieval augmented generation",
    "retrieval-augmented generation",
    "rag",
    "langchain",
    "langgraph",
    "sentence transformers",

    # Computer vision
    "computer vision",
    "opencv",
    "mediapipe",

    # Backend and APIs
    "fastapi",
    "rest api",
    "rest apis",
    "api development",

    # Cloud and deployment
    "aws",
    "docker",
]


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str) -> list[str]:
    normalized_text = normalize_text(text)
    found_skills = []

    for skill in SKILL_KEYWORDS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, normalized_text):
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_text: str, job_description: str) -> dict:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matching_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    return {
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
    }
