import streamlit as st
import requests
from frontend.components.theme import apply_theme, hero, chips

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Upload", page_icon="📄")
apply_theme()
hero("Upload Resumes & Job Description", "Bring candidate resumes and the target role into one clean intake flow.")

st.markdown('<div class="hs-card">', unsafe_allow_html=True)
chips(["PDF / DOCX supported", "Job title + description", "Session-ready intake"])
st.caption("Upload resumes first, then save the matching job description to start a ranking session.")
st.markdown('</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown('<div class="hs-card">', unsafe_allow_html=True)
    st.subheader("1. Upload Resumes")
    uploaded_files = st.file_uploader("Upload PDF or DOCX files", type=["pdf", "docx"], accept_multiple_files=True)
    
    if st.button("Process Resumes"):
        if uploaded_files:
            with st.spinner("Uploading and Parsing Resumes..."):
                files_payload = [("files", (file.name, file.getvalue(), file.type)) for file in uploaded_files]
                response = requests.post(f"{API_URL}/resumes/upload", files=files_payload)
                if response.status_code == 200:
                    st.success(f"Successfully processed {len(uploaded_files)} resumes!")
                else:
                    st.error("Failed to upload resumes.")
        else:
            st.warning("Please upload at least one resume.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="hs-card">', unsafe_allow_html=True)
    st.subheader("2. Job Description")
    jd_title = st.text_input("Job Title")
    jd_text = st.text_area("Paste Job Description Here", height=300)
    
    if st.button("Save Job Description"):
        if jd_title and jd_text:
            with st.spinner("Processing Job Description..."):
                payload = {"title": jd_title, "text": jd_text}
                response = requests.post(f"{API_URL}/jobs/paste", json=payload)
                if response.status_code == 200:
                    data = response.json()
                    st.session_state['jd_id'] = data['jd_id']
                    st.success(f"Job Description Saved! (ID: {data['jd_id']})")
                else:
                    st.error("Failed to save JD.")
        else:
            st.warning("Please provide both title and description.")
    st.markdown('</div>', unsafe_allow_html=True)
