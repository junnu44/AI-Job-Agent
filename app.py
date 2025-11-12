import streamlit as st
from resume_parser import extract_text_from_pdf
from job_scraper import get_job_listings
from matcher import match_jobs
import pandas as pd

st.set_page_config(page_title="AI Job Application Agent", layout="wide")

st.title("🤖 AI Job Application Agent")
st.write("Upload your resume and find matching job openings instantly!")

job_title = st.text_input("Enter desired job title:", "Data Scientist")
location = st.text_input("Enter preferred location:", "Remote")
uploaded_resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_resume:
    st.success("✅ Resume uploaded successfully!")
    resume_text = extract_text_from_pdf(uploaded_resume)
    
    if st.button("Find Matching Jobs"):
        with st.spinner("🔍 Searching and analyzing job listings..."):
            jobs_df = get_job_listings(job_title, location)
            matched_jobs = match_jobs(resume_text, jobs_df)
            
            st.subheader("🎯 Top Matching Jobs:")
            st.dataframe(matched_jobs[["Job Title", "Company", "Similarity", "Link"]])

            st.download_button(
                label="Download Results as CSV",
                data=matched_jobs.to_csv(index=False).encode('utf-8'),
                file_name='matched_jobs.csv',
                mime='text/csv'
            )
else:
    st.info("👆 Please upload your resume to start.")
