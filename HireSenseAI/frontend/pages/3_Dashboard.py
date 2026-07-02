import streamlit as st
import requests
import json
import pandas as pd
from frontend.components.theme import apply_theme, hero, chips

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
apply_theme()
hero("Candidate Dashboard", "Explore candidate-level scores, recommendations, and LLM explanations in one view.")

if 'current_session_id' not in st.session_state:
    st.warning("No active ranking session found. Please run a ranking pipeline first.")
else:
    session_id = st.session_state['current_session_id']
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<div class="hs-card">', unsafe_allow_html=True)
        st.subheader(f"Results for Session {session_id}")
        chips(["Overall score", "Recommendation badge", "LLM analysis"])
    with col2:
        st.download_button(
            label="Download PDF Report",
            data=requests.get(f"{API_URL}/ranking/{session_id}/export").content,
            file_name=f"ranking_{session_id}.pdf",
            mime="application/pdf"
        )
        st.markdown('</div>', unsafe_allow_html=True)
        
    res = requests.get(f"{API_URL}/ranking/{session_id}")
    if res.status_code == 200:
        data = res.json()
        if data.get("status") != "completed":
            st.info("Ranking is not yet complete.")
        else:
            results = data.get("results", [])
            
            # Sidebar selection
            candidate_names = [r['candidate']['name'] for r in results]
            selected_name = st.sidebar.selectbox("Select Candidate", candidate_names)
            
            # Find selected data
            selected_data = next((r for r in results if r['candidate']['name'] == selected_name), None)
            
            if selected_data:
                c = selected_data['candidate']
                s = selected_data['score']
                e = selected_data['evaluation']
                
                # Header
                st.markdown('<div class="hs-card">', unsafe_allow_html=True)
                st.header(c['name'])
                if c.get('email'):
                    st.write(f"📧 {c['email']} | 📱 {c.get('phone', 'N/A')}")
                    
                # Badges
                badge_color = "green" if e['recommendation_badge'] == "Highly Recommended" else "blue" if e['recommendation_badge'] == "Recommended" else "orange" if e['recommendation_badge'] == "Consider" else "red"
                st.markdown(f"**Recommendation:** <span style='color:{badge_color}; font-weight:bold;'>{e['recommendation_badge']}</span>", unsafe_allow_html=True)
                
                st.divider()
                
                # Scores
                st.subheader("Match Scores")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Overall Score", f"{s['overall_score']:.1f}/100")
                col2.metric("Skill Match", f"{s['skill_match_score']:.1f}%")
                col3.metric("Project Relevance", f"{s['project_match_score']:.1f}%")
                col4.metric("Experience Match", f"{s['experience_match_score']:.1f}%")
                
                st.divider()
                
                # LLM Evaluation
                st.subheader("AI Analysis")
                col_left, col_right = st.columns(2)
                
                with col_left:
                    st.markdown("#### Summary")
                    st.info(e['summary'])
                    
                    st.markdown("#### Why Suitable?")
                    st.success(e['suitability_reason'])
                    
                with col_right:
                    st.markdown("#### Missing Skills")
                    st.warning(e['missing_skills'])
                    
                    st.markdown("#### Ranking Explanation")
                    st.write(e['ranking_explanation'])
                    
                st.divider()
                
                # Interview Questions
                st.subheader("Suggested Interview Questions")
                try:
                    questions = json.loads(e['interview_questions'])
                    for i, q in enumerate(questions, 1):
                        st.markdown(f"{i}. {q}")
                except:
                    st.write(e['interview_questions'])
                st.markdown('</div>', unsafe_allow_html=True)
                    
    else:
        st.error("Failed to fetch ranking results.")
