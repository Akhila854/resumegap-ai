import os
import streamlit as st
import requests
from streamlit.errors import StreamlitSecretNotFoundError


try:
    API_URL = st.secrets["API_URL"]
except (KeyError, StreamlitSecretNotFoundError):
    API_URL = os.getenv(
        "API_URL",
        "http://127.0.0.1:8000/analyze"
    )


st.set_page_config(
    page_title="ResumeGap AI",
    page_icon="📄",
    layout="wide",
)


st.title("📄 ResumeGap AI")

st.subheader(
    "Find the gaps between your resume and your dream job."
)

st.write(
    "Compare your resume with a job description, "
    "identify missing skills, and improve your existing "
    "resume bullet points using evidence from your experience."
)

st.info(
    "Privacy: Your resume and job description are sent "
    "to the analysis service for processing. This app does "
    "not intentionally store them."
)


st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Your Resume")

    resume_text = st.text_area(
        "Paste your resume text",
        height=300,
        placeholder="Paste your resume here...",
    )

with col2:
    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the target job description",
        height=300,
        placeholder="Paste the job description here...",
    )


if st.button(
    "Analyze My Resume",
    type="primary",
    use_container_width=True,
):

    if len(resume_text.strip()) < 50:
        st.error("Please provide at least 50 characters of resume text.")

    elif len(job_description.strip()) < 50:
        st.error("Please provide at least 50 characters of job description.")

    else:
        with st.spinner("Analyzing your resume..."):

            try:
                response = requests.post(
                    API_URL,
                    json={
                        "resume_text": resume_text,
                        "job_description": job_description,
                    },
                    timeout=120,
                )

                response.raise_for_status()

                result = response.json()

                st.success("Resume analysis completed!")

                st.divider()

                st.header("Your Analysis")

                matching, missing = st.columns(2)

                with matching:
                    st.subheader("✅ Matching Skills")

                    for skill in result["matching_skills"]:
                        st.write(f"✓ {skill}")

                    if not result["matching_skills"]:
                        st.write("No matching skills found.")

                with missing:
                    st.subheader("📌 Skills Not Found in Resume")

                    for skill in result["missing_skills"]:
                        st.write(f"• {skill}")

                    if not result["missing_skills"]:
                        st.write("No missing skills found.")

                st.divider()

                st.header("Improved Resume Bullet Points")

                for index, bullet in enumerate(
                    result["improved_bullets"],
                    start=1,
                ):

                    with st.expander(
                        f"Improved Bullet {index}"
                    ):

                        st.write("**Original:**")
                        st.write(bullet["original_text"])

                        st.write("**Suggested improvement:**")
                        st.write(bullet["improved_text"])

                        st.caption(
                            f"Evidence source: {bullet['evidence']}"
                        )

                if not result["improved_bullets"]:
                    st.info(
                        "No bullet point improvements were generated."
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to the backend. "
                    "Please start FastAPI first."
                )

            except requests.exceptions.Timeout:
                st.error(
                    "The analysis took too long. Please try again."
                )

            except requests.exceptions.HTTPError:
                st.error(
                    "The analysis service returned an error. "
                    "Please try again later."
                )

            except requests.exceptions.RequestException:
                st.error(
                    "A network error occurred. Please try again."
                )