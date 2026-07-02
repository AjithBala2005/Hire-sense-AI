import streamlit as st
import requests
import time
from frontend.components.theme import apply_theme, hero, chips

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Ranking", page_icon="🏆")
apply_theme()
hero("Run AI Candidate Ranking", "Select a job description and launch the scoring pipeline for the current candidate pool.")

# Get list of JDs to select from
try:
    jds = requests.get(f"{API_URL}/jobs/").json()
except:
    jds = []

if not jds:
    st.warning("No Job Descriptions found. Please go to the Upload page and add one.")
else:
    jd_options = {jd['id']: jd['title'] for jd in jds}

    st.markdown('<div class="hs-card">', unsafe_allow_html=True)
    chips(["Live session tracking", "Sorting by overall score", "LLM explanation saved"])

    # Pre-select if we just uploaded one
    default_idx = 0
    if 'jd_id' in st.session_state and st.session_state['jd_id'] in jd_options:
        default_idx = list(jd_options.keys()).index(st.session_state['jd_id'])

    selected_jd_id = st.selectbox("Select Job Description", options=list(jd_options.keys()), format_func=lambda x: jd_options[x], index=default_idx)

    if st.button("Start Ranking Pipeline", type="primary"):
        with st.spinner("Initializing ranking pipeline..."):
            response = requests.post(f"{API_URL}/ranking/run", json={"jd_id": selected_jd_id})
            if response.status_code == 200:
                data = response.json()
                session_id = data['session_id']
                st.session_state['current_session_id'] = session_id
                st.success(f"Pipeline started! Session ID: {session_id}")
            else:
                st.error("Failed to start pipeline.")

    if 'current_session_id' in st.session_state:
        session_id = st.session_state['current_session_id']
        st.write(f"**Tracking Session:** {session_id}")

        if st.button("Check Status / Refresh"):
            res = requests.get(f"{API_URL}/ranking/{session_id}")
            if res.status_code == 200:
                data = res.json()
                status = data.get("status")

                if status == "running":
                    st.info("Pipeline is currently running. Please wait...")
                elif status == "completed":
                    st.success("Ranking Completed! Head over to the Dashboard to see results.")
                    st.json([{"Candidate": r['candidate']['name'], "Score": r['score']['overall_score']} for r in data.get('results', [])])
                else:
                    st.error(f"Pipeline failed or unknown status: {status}")
    st.markdown('</div>', unsafe_allow_html=True)
