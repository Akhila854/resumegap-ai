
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
    "natural language processing": ["natural language processing", "nlp"],
    "computer vision": ["computer vision"],
    "opencv": ["opencv"],
    "mediapipe": ["mediapipe"],
    "large language models": ["large language models", "large language model", "llm", "llms"],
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
    "object-oriented programming": ["object-oriented programming", "oop"],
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
    """Normalize text for consistent skill matching."""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def contains_skill(text: str, alias: str) -> bool:
    """Check whether a skill alias occurs as a whole phrase."""
    pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"
    return bool(re.search(pattern, text))


def extract_skills(text: str) -> list[str]:
    """Extract recognized technical skills."""
    normalized_text = normalize_text(text)
    found_skills = []

    for canonical_name, aliases in SKILL_ALIASES.items():
        if any(contains_skill(normalized_text, alias) for alias in aliases):
            found_skills.append(canonical_name)

    return found_skills


def compare_skills(resume_text: str, job_description: str) -> dict:
    """Compare recognized skills in a resume and job description."""
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matching_skills = sorted(resume_skills & job_skills)
    missing_skills = sorted(job_skills - resume_skills)

    return {
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
    }


def clean_statement(statement: str) -> str:
    """Remove section headings from a job-description statement."""

    headings = [
        "responsibilities:",
        "responsibility:",
        "qualifications:",
        "qualification:",
        "requirements:",
        "required skills:",
        "preferred skills:",
    ]

    cleaned = statement.strip(" \t-*•")

    for heading in headings:
        if cleaned.lower().startswith(heading):
            cleaned = cleaned[len(heading):].strip()
            break

    return cleaned


def categorize_job_description(job_description: str) -> dict:
    """Categorize recognized skills and job-description statements."""

    # Preserve newlines so separate JD sections can be identified.
    statements = [
        item.strip(" \t-*•")
        for item in re.split(r"[\n]+|(?<=[.!?])\s+", job_description)
        if item.strip(" \t-*•")
    ]

    preferred_cues = [
        "preferred",
        "preferably",
        "nice to have",
        "good to have",
        "bonus",
        "desirable",
        "plus",
        "advantage",
        "optional",
    ]

    responsibility_cues = [
        "responsible for",
        "you will",
        "you'll",
        "build",
        "develop",
        "design",
        "implement",
        "maintain",
        "create",
        "manage",
        "support",
        "deploy",
        "analyze",
        "collaborate",
        "work on",
    ]

    qualification_cues = [
        "bachelor",
        "master",
        "degree",
        "phd",
        "qualification",
        "certification",
        "years of experience",
        "year of experience",
        "graduate",
        "educational background",
    ]

    required_skills = set()
    preferred_skills = set()
    responsibilities = set()
    qualifications = set()

    for raw_statement in statements:
        statement = clean_statement(raw_statement)

        if not statement:
            continue

        normalized_statement = normalize_text(statement)

        statement_skills = extract_skills(statement)

        is_preferred = any(
            cue in normalized_statement
            for cue in preferred_cues
        )

        # Keep data pipelines out of skill requirements when
        # they occur only in a responsibility statement.
        is_responsibility = any(
            re.search(r"\b" + re.escape(cue) + r"\b", normalized_statement)
            for cue in responsibility_cues
        )

        is_qualification = any(
            cue in normalized_statement
            for cue in qualification_cues
        )

        if is_preferred:
            preferred_skills.update(statement_skills)
        elif not is_responsibility and not is_qualification:
            required_skills.update(statement_skills)

        if is_responsibility:
            responsibilities.add(statement)

        if is_qualification:
            qualifications.add(statement)

    # Required takes precedence if a skill appears in both categories.
    preferred_skills -= required_skills

    return {
        "required_skills": sorted(required_skills),
        "preferred_skills": sorted(preferred_skills),
        "responsibilities": sorted(responsibilities),
        "qualifications": sorted(qualifications),
    }