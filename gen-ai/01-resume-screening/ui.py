import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/screen"

st.title("Resume Screening")

resume = st.file_uploader("Resume (PDF)", type="pdf")
job_description = st.text_area("Job description", height=200)

if st.button("Screen"):
    if resume is None or not job_description.strip():
        st.warning("Add a resume and a job description first.")
        st.stop()

    with st.spinner("Screening..."):
        try:
            response = requests.post(
                API_URL,
                files={"resume": (resume.name, resume.getvalue(), "application/pdf")},
                data={"job_description": job_description},
                timeout=180,
            )
        except requests.RequestException:
            st.error("Could not reach the API. Is it running?")
            st.stop()

    if response.status_code != 200:
        st.error(f"Error {response.status_code}: {response.text}")
        st.stop()

    result = response.json()
    st.subheader(result["status"])
    st.metric("Skill match", f"{result['skill_match_percent']}%")
    st.write("Matched:", ", ".join(result["matched_skills"]) or "None")
    st.write("Missing:", ", ".join(result["missing_skills"]) or "None")
    st.write("Experience (years):", result["experience_years"])
    st.write("Experience fits:", "Yes" if result["experience_ok"] else "No")
    st.caption("This is a suggestion. A person makes the final decision.")