import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/upload-resumes/"

st.set_page_config(page_title="AI Resume Screening System")

st.title("AI Resume Screening System")
st.write("Upload resumes and rank candidates using AI")

job_description = st.text_area(
    "Enter Job Description",
    height=200
)

uploaded_files = st.file_uploader(
    "Upload Resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

if st.button("Analyze Candidates"):

    if job_description and uploaded_files:

        files = []

        for file in uploaded_files:
            files.append(
                (
                    "files",
                    (
                        file.name,
                        file.getvalue(),
                        file.type
                    )
                )
            )

        response = requests.post(
            API_URL,
            data={"job_description": job_description},
            files=files
        )

        if response.status_code == 200:
            data = response.json()

            candidates = data["ranked_candidates"]

            df = pd.DataFrame(candidates)

            st.success("Analysis Complete")
            st.dataframe(df)

        else:
            st.error("API Error")

        st.warning("Please upload resumes and enter job description")