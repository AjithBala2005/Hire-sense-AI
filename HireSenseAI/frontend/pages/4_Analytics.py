import streamlit as st
import requests
import pandas as pd
from frontend.components.theme import apply_theme, hero, chips

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Analytics", page_icon="📈", layout="wide")
apply_theme()
hero("Candidate Analytics", "See score spread, recommendation mix, and a comparison table for the active session.")

if 'current_session_id' not in st.session_state:
    st.warning("No active ranking session found.")
else:
    session_id = st.session_state['current_session_id']
    res = requests.get(f"{API_URL}/ranking/{session_id}")
    
    if res.status_code == 200:
        data = res.json()
        if data.get("status") == "completed":
            results = data.get("results", [])
            
            # Prepare DataFrame
            df_data = []
            for r in results:
                df_data.append({
                    "Name": r['candidate']['name'],
                    "Overall Score": r['score']['overall_score'],
                    "Skill Match": r['score']['skill_match_score'],
                    "Experience Match": r['score']['experience_match_score'],
                    "Recommendation": r['evaluation']['recommendation_badge']
                })
            df = pd.DataFrame(df_data)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown('<div class="hs-card">', unsafe_allow_html=True)
                st.subheader("Score Distribution")
                score_bins = pd.cut(df["Overall Score"], bins=5)
                score_distribution = score_bins.value_counts().sort_index().to_frame(name="Count")
                st.bar_chart(score_distribution)
                st.markdown('</div>', unsafe_allow_html=True)
                
            with col2:
                st.markdown('<div class="hs-card">', unsafe_allow_html=True)
                st.subheader("Recommendation Breakdown")
                rec_counts = df['Recommendation'].value_counts().reset_index()
                rec_counts.columns = ['Recommendation', 'Count']
                rec_counts = rec_counts.set_index('Recommendation')
                st.bar_chart(rec_counts)
                st.markdown('</div>', unsafe_allow_html=True)
                
            st.markdown('<div class="hs-card">', unsafe_allow_html=True)
            chips(["Score spread", "Recommendation distribution", "Comparison table"])
            st.subheader("Candidate Comparison Table")
            st.dataframe(df, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
        else:
            st.info("Ranking is not yet complete.")
    else:
        st.error("Failed to fetch analytics.")
