
import re

# Canonical skill names mapped to their accepted variations.
SKILL_ALIASES = {
    "python": ["python"],
"sql": ["sql"],
"pandas": ["pandas"],
"numpy": ["numpy"],
"git": ["git"],

"machine learning": ["machine learning", "ml"],
"deep learning": ["deep learning"],
"scikit-learn": ["scikit-learn", "sklearn"],
"tensorflow": ["tensorflow"],
"keras": ["keras"],
"pytorch": ["pytorch"],

"natural language processing": [
    "natural language processing", "nlp"
],
"large language models": [
    "large language models", "large language model",
    "llm", "llms"
],
"generative ai": ["generative ai", "genai"],
"retrieval-augmented generation": [
    "retrieval augmented generation",
    "retrieval-augmented generation",
    "rag"
],
"langchain": ["langchain"],
"langgraph": ["langgraph"],
"sentence transformers": ["sentence transformers"],

"computer vision": ["computer vision"],
"opencv": ["opencv"],
"mediapipe": ["mediapipe"],

"fastapi": ["fastapi"],
"rest api": ["rest api", "rest apis"],
"api development": ["api development"],

"aws": ["aws"],
"docker": ["docker"],
}


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def contains_skill(text: str, alias: str) -> bool:
    pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"
    return bool(re.search(pattern, text))


def extract_skills(text: str) -> list[str]:
    normalized_text = normalize_text(text)
    found_skills = []

    for canonical_name, aliases in SKILL_ALIASES.items():
        if any(
            contains_skill(normalized_text, alias)
            for alias in aliases
        ):
            found_skills.append(canonical_name)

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
