import streamlit as st
from src.helper import extract_text_from_pdf, ask_openai
from src.job_api import fetch_indeed_jobs, fetch_naukri_jobs

st.set_page_config(page_title="AI Job Recommender", layout="wide")

st.title("🚀 AI Job Recommender")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("Analyzing your resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)
        
        summary = ask_openai(
            f"Summarize this resume highlighting skills, education, and experience:\n\n{resume_text}"
        )
        
        gaps = ask_openai(
            f"Analyze this resume and highlight missing skills and improvements:\n\n{resume_text}"
        )
        
        roadmap = ask_openai(
            f"Suggest a future roadmap based on this resume:\n\n{resume_text}"
        )
    
    st.success("Resume Analysis Completed!")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Summary", "Skill Gaps", "Roadmap", "Jobs"])
    
    with tab1:
        st.write(summary)
    
    with tab2:
        st.write(gaps)
    
    with tab3:
        st.write(roadmap)
    
    with tab4:
        if st.button("Get Job Recommendations"):
            with st.spinner("Finding jobs for you..."):
                keywords = ask_openai(
                    f"Give job titles/keywords from this summary (comma-separated):\n{summary}"
                )
                
                indeed_jobs = fetch_indeed_jobs(keywords, location="India", rows=40)
                naukri_jobs = fetch_naukri_jobs(keywords, rows=40)
            
            st.write(f"Keywords: {keywords}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Indeed Jobs")
                for job in indeed_jobs:
                    st.write(f"**{job.get('title')}** - {job.get('companyName')}")
                    st.write(f"Location: {job.get('location')}")
                    st.write(f"[View Job]({job.get('link')})")
                    st.write("---")
            
            with col2:
                st.subheader("Naukri Jobs")
                for job in naukri_jobs:
                    st.write(f"**{job.get('title')}** - {job.get('companyName')}")
                    st.write(f"Location: {job.get('location')}")
                    st.write(f"[View Job]({job.get('url')})")
                    st.write("---")