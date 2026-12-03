
import os
import streamlit as st
import requests
from streamlit.errors import StreamlitSecretNotFoundError


# Read the backend URL from Streamlit secrets or environment variables.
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

                # Get the skills detected by the backend.
                matching_skills = result["matching_skills"]
                missing_skills = result["missing_skills"]

                # Calculate the technical skill match percentage.
                total_skills = (
                    len(matching_skills) + len(missing_skills)
                )

                if total_skills > 0:
                    match_percentage = (
                        len(matching_skills) / total_skills
                    ) * 100

                    # Display summary metrics.
                    metric1, metric2, metric3 = st.columns(3)

                    with metric1:
                        st.metric(
                            "Skill Match",
                            f"{match_percentage:.1f}%"
                        )

                    with metric2:
                        st.metric(
                            "Matching Skills",
                            len(matching_skills)
                        )

                    with metric3:
                        st.metric(
                            "Missing Skills",
                            len(missing_skills)
                        )

                    st.progress(
                        match_percentage / 100,
                        text=(
                            f"{match_percentage:.1f}% of recognized "
                            "technical skills matched"
                        )
                    )

                else:
                    st.info(
                        "No recognized technical skills were found "
                        "in the job description."
                    )

                st.caption(
                    "This percentage measures recognized technical "
                    "skill overlap. It is not an overall job suitability score."
                )

                st.divider()

                # Display matching and missing skills.
                matching, missing = st.columns(2)

                with matching:
                    st.subheader("✅ Matching Skills")

                    for skill in matching_skills:
                        st.write(f"✓ {skill}")

                    if not matching_skills:
                        st.write("No matching skills found.")

                with missing:
                    st.subheader("📌 Skills Not Detected in Resume")

                    for skill in missing_skills:
                        st.write(f"• {skill}")

                    if not missing_skills:
                        st.write("No missing skills found.")

                
                st.divider()

                # Display categorized job description requirements.
                st.header("Job Description Breakdown")

                required_skills = result.get("required_skills", [])
                preferred_skills = result.get("preferred_skills", [])
                responsibilities = result.get("responsibilities", [])
                qualifications = result.get("qualifications", [])

                category1, category2 = st.columns(2)

                with category1:
                    st.subheader("🔴 Required Skills")

                    if required_skills:
                        for skill in required_skills:
                            st.write(f"• {skill}")
                    else:
                        st.write("No required skills identified.")

                with category2:
                    st.subheader("⭐ Preferred Skills")

                    if preferred_skills:
                        for skill in preferred_skills:
                            st.write(f"• {skill}")
                    else:
                        st.write("No preferred skills identified.")

                st.divider()

                category3, category4 = st.columns(2)

                with category3:
                    st.subheader("📋 Responsibilities")

                    if responsibilities:
                        for responsibility in responsibilities:
                            st.write(f"• {responsibility}")
                    else:
                        st.write("No responsibilities identified.")

                with category4:
                    st.subheader("🎓 Qualifications")

                    if qualifications:
                        for qualification in qualifications:
                            st.write(f"• {qualification}")
                    else:
                        st.write("No qualifications identified.")

                    st.divider()

                    # Display improved resume bullet points.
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
                    "Please check that the analysis service is running."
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
