# ResumeGap AI

**An evidence-based AI resume analyzer that helps freshers identify skill gaps and improve their resumes for AI/ML job applications.**

ResumeGap AI compares a candidate's resume with a target job description, identifies matching and missing skills, and generates improved resume bullet points grounded in the candidate's original experience.

The goal is simple: help candidates present their real skills more effectively — without inventing experience or achievements.

## Features

- **Skill matching:** Identifies skills found in both the resume and job description.
- **Skill gap analysis:** Highlights job-description skills not detected in the resume. These are not proof that the candidate lacks those skills.
- **AI-powered bullet improvement:** Suggests clearer, stronger resume bullet points.
- **Evidence-based rewriting:** Links every suggested bullet to its original resume text.
- **Validation safeguards:** Checks evidence references and flags unsupported numbers and selected unsupported claims.
- **Rate limiting:** Limits API requests to help protect the backend.

## Tech Stack

- **Backend:** Python, FastAPI, Pydantic
- **Frontend:** Streamlit
- **AI:** Groq API
- **Validation and testing:** Pytest
- **Rate limiting:** SlowAPI

## Project Structure

```text
resumegap-ai/
├── app/
│   ├── main.py
│   ├── schemas.py
│   ├── analyzer.py
│   ├── evidence.py
│   └── ai_service.py
├── tests/
├── frontend.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Akhila854/resumegap-ai.git
cd resumegap-ai
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your real API key or share it publicly.

### 5. Start the backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend.py
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/analyze` | Analyze a resume against a job description |

The `/analyze` endpoint accepts resume text and job description text and returns matching skills, missing skills, and improved resume bullets.

## Running Tests

```bash
python -m pytest -v
```

## Responsible AI Approach

ResumeGap AI is designed to improve how candidates communicate their experience, not fabricate qualifications.

- Improved bullets must reference existing resume evidence.
- Unsupported numerical claims are rejected.
- Selected unsupported claims are flagged.
- Missing skills mean they were not detected in the supplied resume, not necessarily that the candidate does not possess them.

AI-generated suggestions should always be reviewed before being added to a resume.

## Current Limitations

- Skill extraction currently relies on keyword matching.
- Unsupported-claim detection uses a conservative set of validation rules and is not a complete factuality guarantee.
- Resume and job description text are sent to the configured Groq API for analysis.

Avoid submitting sensitive personal information.

## Future Improvements

- PDF and DOCX resume upload
- Improved skill synonym and semantic matching
- More comprehensive factual consistency checks
- Deployment with a public demo
- Additional resume analysis metrics

## Author

**Akhila Arekal Ravi**

- [LinkedIn](https://www.linkedin.com/in/akhila-arekal-ravi-51846b205)
- [GitHub](https://github.com/Akhila854)

---

*Built as a practical AI engineering portfolio project.*