
import re

# Technical skills and their accepted variations.
# Scope: AI/ML, software engineering, cloud, DevOps and data engineering.

SKILL_ALIASES = {
    # Programming languages
    "python": ["python"],
    "java": ["java"],
    "c++": ["c++"],
    "c#": ["c#"],
    "javascript": ["javascript", "js"],
    "typescript": ["typescript", "ts"],
    "go": ["golang"],
    "rust": ["rust"],
    "php": ["php"],
    "ruby": ["ruby"],
    "r programming": ["r programming", "r language"],
    "sql": ["sql"],

    # Data analysis
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scipy": ["scipy"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "excel": ["microsoft excel", "excel"],
    "power bi": ["power bi"],
    "tableau": ["tableau"],

    # AI and machine learning
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "keras": ["keras"],
    "pytorch": ["pytorch"],
    "xgboost": ["xgboost"],
    "natural language processing": [
        "natural language processing", "nlp"
    ],
    "computer vision": ["computer vision"],
    "opencv": ["opencv"],
    "mediapipe": ["mediapipe"],
    "large language models": [
        "large language models",
        "large language model",
        "llm",
        "llms",
    ],
    "generative ai": ["generative ai", "genai"],
    "retrieval-augmented generation": [
        "retrieval augmented generation",
        "retrieval-augmented generation",
        "rag",
    ],
    "langchain": ["langchain"],
    "langgraph": ["langgraph"],
    "sentence transformers": ["sentence transformers"],
    "transformers": ["transformers", "hugging face transformers"],
    "reinforcement learning": ["reinforcement learning"],
    "neural networks": ["neural networks", "neural network"],
    "feature engineering": ["feature engineering"],

    # Backend and API development
    "fastapi": ["fastapi"],
    "flask": ["flask"],
    "django": ["django"],
    "node.js": ["node.js", "nodejs"],
    "express.js": ["express.js", "expressjs"],
    "spring boot": ["spring boot"],
    "rest api": ["rest api", "rest apis", "restful api", "restful apis"],
    "graphql": ["graphql"],
    "api development": ["api development"],
    "microservices": ["microservices", "microservice"],
    "websockets": ["websockets", "web socket"],

    # Frontend development
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "react": ["react", "react.js", "reactjs"],
    "angular": ["angular"],
    "vue.js": ["vue.js", "vuejs"],
    "next.js": ["next.js", "nextjs"],
    "tailwind css": ["tailwind css", "tailwind"],

    # Databases and storage
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "sqlite": ["sqlite"],
    "mongodb": ["mongodb", "mongo db"],
    "redis": ["redis"],
    "elasticsearch": ["elasticsearch"],
    "dynamodb": ["dynamodb"],
    "firebase": ["firebase"],

    # Cloud platforms
    "aws": ["aws", "amazon web services"],
    "microsoft azure": ["microsoft azure", "azure"],
    "google cloud": ["google cloud", "gcp"],
    "cloud computing": ["cloud computing"],

    # DevOps and infrastructure
    "docker": ["docker", "containerization"],
    "kubernetes": ["kubernetes", "k8s"],
    "ci/cd": ["ci/cd", "continuous integration", "continuous deployment"],
    "github actions": ["github actions"],
    "jenkins": ["jenkins"],
    "terraform": ["terraform"],
    "linux": ["linux"],
    "git": ["git"],
    "github": ["github"],

    # Software engineering fundamentals
    "object-oriented programming": [
        "object-oriented programming", "oop"
    ],
    "data structures": ["data structures"],
    "algorithms": ["algorithms"],
    "system design": ["system design"],
    "software testing": ["software testing", "software test"],
    "unit testing": ["unit testing", "unit tests"],
    "integration testing": ["integration testing"],
    "pytest": ["pytest"],
    "debugging": ["debugging"],
    "agile": ["agile", "agile methodology"],
    "software development": ["software development"],
    "design patterns": ["design patterns"],

    # Data engineering
    "apache spark": ["apache spark", "pyspark"],
    "apache kafka": ["apache kafka", "kafka"],
    "etl": ["etl", "extract transform load"],
    "data pipelines": ["data pipelines", "data pipeline"],
    "airflow": ["airflow", "apache airflow"],
    "data engineering": ["data engineering"],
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
