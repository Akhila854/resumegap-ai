# 📄 ResumeGap AI

**An evidence-based AI resume analyzer that helps early-career candidates identify skill gaps, understand job requirements, and improve their existing resume bullet points.**

ResumeGap AI compares a candidate's resume with a target job description and provides a structured analysis of how their recognized technical skills overlap with the role.

It also breaks down the job description into required skills, preferred skills, responsibilities, and qualifications, while using AI to suggest meaningful resume bullet improvements grounded in the candidate's original experience.

**Core principle: Improve how candidates communicate their real experience without inventing skills, responsibilities, metrics, or achievements.**

---

## 🚀 Features

### 1. Technical Skill Matching

- Extracts recognized technical skills from resume text and job descriptions.
- Identifies skills appearing in both documents.
- Calculates a technical skill overlap percentage.
- Supports AI/ML, programming, backend development, databases, cloud, DevOps, and data engineering skills.

### 2. Skill Gap Analysis

- Identifies job-description skills not detected in the resume.
- Separates matching skills from missing skills.
- Helps candidates identify areas that may need further learning or clearer resume representation.

**Important:** A skill not detected in the submitted resume does not necessarily mean the candidate does not possess that skill.

### 3. Job Description Breakdown

Automatically categorizes job-description content into four sections:

| Category | Description |
|---|---|
| Required Skills | Recognized technical skills identified as required |
| Preferred Skills | Skills associated with preferred or nice-to-have wording |
| Responsibilities | Extracted job responsibilities |
| Qualifications | Extracted education and experience requirements |

This feature uses rule-based keyword and sentence classification.

### 4. AI-Powered Resume Bullet Improvement

- Uses the Groq API to generate improved versions of existing resume bullet points.
- Focuses on clarity, readability, sentence structure, and professional presentation.
- Prioritizes meaningful improvements instead of superficial word replacements.
- Returns up to five suggestions.

### 5. Evidence-Based Validation

Every generated bullet improvement must reference an original resume evidence item.

Validation safeguards include:

- Evidence ID validation.
- Rejection of unsupported numerical claims.
- Detection of selected unsupported technical or achievement-related terms.
- Rejection of generic personal statements.
- Filtering of incomplete resume statements.
- Rejection of unchanged or overly similar suggestions.

If a resume contains no meaningful statements to improve, the application returns no suggestions rather than inventing achievements.

### 6. API Protection

- FastAPI backend.
- Pydantic request and response validation.
- SlowAPI rate limiting.
- Logging and error handling.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Backend | FastAPI |
| Frontend | Streamlit |
| AI Integration | Groq API |
| LLM | `openai/gpt-oss-120b` |
| Data Validation | Pydantic |
| API Server | Uvicorn |
| Rate Limiting | SlowAPI |
| Environment Configuration | python-dotenv |
| HTTP Requests | Requests |
| Testing | Pytest |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User enters resume text and job description"] --> B["Streamlit Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["Technical Skill Extraction"]
    C --> E["Job Description Categorization"]
    C --> F["Resume Evidence Extraction"]
    D --> G["Skill Comparison"]
    E --> H["Required Skills, Preferred Skills, Responsibilities and Qualifications"]
    F --> I["Groq LLM"]
    I --> J["Evidence and Content Validation"]
    G --> K["Structured Analysis Response"]
    H --> K
    J --> K
    K --> L["Streamlit Results Dashboard"]
```

### Analysis Workflow

1. The user pastes resume text and a target job description into the Streamlit interface.
2. Streamlit sends the input to the FastAPI `/analyze` endpoint.
3. The skill analyzer extracts recognized technical skills.
4. The comparison engine identifies matching and missing skills.
5. The job-description analyzer categorizes requirements and responsibilities.
6. The evidence extractor identifies usable statements from the resume.
7. The Groq LLM generates potential bullet-point improvements.
8. Validation rules reject unsupported or insufficiently meaningful suggestions.
9. FastAPI returns structured JSON results.
10. Streamlit displays the analysis.

---

## 📁 Project Structure

```text
resumegap-ai/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── analyzer.py
│   ├── evidence.py
│   └── ai_service.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_evidence.py
│   ├── test_ai_service.py
│   ├── test_ai_validation.py
│   ├── test_schemas.py
│   └── test_rate_limit.py
│
├── frontend.py
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- pip
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/Akhila854/resumegap-ai.git

cd resumegap-ai
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

For running tests, also install the development dependencies:

```bash
pip install -r requirements-dev.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

The application uses this key to access the Groq API for resume bullet improvement.

**Security:** Never commit your `.env` file or expose your API key in public repositories.

---

## ▶️ Running the Application Locally

The application has two components: a FastAPI backend and a Streamlit frontend.

Both must be running.

### 1. Start the Backend

Open a terminal and run:

```bash
uvicorn app.main:app --reload
```

The backend runs at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 2. Start the Frontend

Open a second terminal and activate the virtual environment.

Run:

```bash
streamlit run frontend.py
```

The Streamlit application will open in your browser, usually at:

```text
http://localhost:8501
```

### 3. Use ResumeGap AI

1. Paste your resume text.
2. Paste the target job description.
3. Click the analysis button.
4. Review matching and missing skills.
5. Examine the job-description breakdown.
6. Review evidence-based resume bullet improvements, if available.

The current application uses text input rather than PDF or DOCX uploads.

---

## 🔌 API Documentation

ResumeGap AI exposes three endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Backend health check |
| POST | `/analyze` | Analyze resume against a job description |

### POST `/analyze`

**Request body:**

```json
{
  "resume_text": "Python developer with experience in machine learning and FastAPI.",
  "job_description": "Required: Python and machine learning. Nice to have: Docker."
}
```

Both text fields must contain at least 50 characters.

Maximum input lengths:

- Resume text: 12,000 characters.
- Job description: 15,000 characters.

**Response structure:**

```json
{
  "matching_skills": [
    "machine learning",
    "python"
  ],
  "missing_skills": [
    "docker"
  ],
  "required_skills": [
    "machine learning",
    "python"
  ],
  "preferred_skills": [
    "docker"
  ],
  "responsibilities": [],
  "qualifications": [],
  "improved_bullets": [
    {
      "original_text": "Original resume statement",
      "improved_text": "Improved resume statement",
      "evidence": "R1"
    }
  ]
}
```

The example response illustrates the response format. Actual results depend on the submitted text and AI validation.

**Rate limit:** Five analysis requests per minute per client IP address.

---

## 📊 Understanding the Skill Match Percentage

The skill match percentage measures overlap between recognized technical skills in the resume and job description.

```text
Skill Match Percentage =
(Matching Skills / Total Recognized Job Skills) × 100
```

For example:

- Matching skills: 4
- Missing skills: 6
- Total recognized job skills: 10

```text
(4 / 10) × 100 = 40%
```

This is a technical skill overlap metric, **not an overall job suitability score or probability of getting hired**.

---

## 🧪 Testing

The project includes automated tests for:

- Technical skill extraction and comparison.
- Job-description categorization.
- Resume evidence extraction.
- Evidence validation.
- AI response validation.
- Unsupported numbers and claims.
- Generic suggestion filtering.
- API schemas.
- Rate limiting.

Run the complete test suite:

```bash
python -m pytest -q
```

**Latest local test result: 47 passed.**

---

## 🔐 Responsible AI and Privacy

ResumeGap AI is designed to help candidates communicate their existing experience more effectively.

The application follows several safeguards:

- It does not intentionally store submitted resume or job-description text.
- AI-generated bullet improvements must reference original resume evidence.
- Unsupported numerical claims are rejected.
- Selected unsupported claims are filtered.
- Generic statements are excluded from bullet improvement.
- Missing skills are described as skills not detected in the submitted resume.

**Privacy consideration:** Resume and job-description text are sent to the configured backend and the Groq API for processing. The application does not intentionally store this text, but this should not be interpreted as a guarantee about third-party provider retention. Avoid submitting sensitive personal information.

Always review AI-generated suggestions before adding them to a resume.

---

## 🚧 Current Limitations

- Skill extraction relies on a predefined technical skill dictionary and keyword matching.
- Skill aliases and synonyms are not exhaustive.
- Job-description categorization uses rule-based keyword and sentence detection, so some differently worded statements may be missed or misclassified.
- The skill match percentage measures recognized technical skill overlap only.
- AI-generated bullet improvements depend on the quality of the original resume text.
- Evidence validation uses conservative rules and does not guarantee complete factual accuracy.
- The application currently accepts pasted text rather than PDF or DOCX uploads.

---

## 🌐 Deployment

The project uses separate hosting services for its backend and frontend.

**Backend:** Render

```text
https://resumegap-ai-dzvf.onrender.com
```

Health check:

```text
https://resumegap-ai-dzvf.onrender.com/health
```

API documentation:

```text
https://resumegap-ai-dzvf.onrender.com/docs
```

**Frontend:** Streamlit Community Cloud.

The frontend connects to the backend through an `API_URL` configuration.

For Streamlit deployment, configure the application secret:

```toml
API_URL = "https://resumegap-ai-dzvf.onrender.com/analyze"
```

The backend requires the `GROQ_API_KEY` environment variable.

---

## 🔮 Possible Future Enhancements

- Expand the technical skill dictionary and alias coverage.
- Improve semantic skill recognition.
- Improve job-description section detection.
- Strengthen factual consistency validation.
- Add more comprehensive automated tests.

---

## 👩‍💻 Author

**Akhila Arekal Ravi**

- [GitHub](https://github.com/Akhila854)
- [LinkedIn](https://www.linkedin.com/in/akhila-arekal-ravi-51846b205)

**Project Repository:**  
[github.com/Akhila854/resumegap-ai](https://github.com/Akhila854/resumegap-ai)

---

*Built as a practical AI engineering portfolio project.*