import streamlit as st
from frontend.components.theme import apply_theme, hero, chips

st.set_page_config(
    page_title="HireSense AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

hero("HireSense AI", "An AI candidate ranking workspace with resume parsing, JD matching, analytics, and chat.")

left, right = st.columns([1.4, 1])

with left:
    st.markdown('<div class="hs-card">', unsafe_allow_html=True)
    st.subheader("Intelligent Candidate Ranking")
    st.write(
        "HireSense AI semantically understands resumes and job descriptions to help you shortlist stronger candidates faster."
    )
    chips(["Upload resumes", "Rank candidates", "Review dashboards", "Analyze trends", "Chat with candidates"])
    st.markdown(
        """
        <div style='margin-top:0.9rem; color:#475569; line-height:1.7;'>
            1. Upload resumes and a job description.<br>
            2. Rank candidates using the AI scoring engine.<br>
            3. Review the dashboard for explanations and interview questions.<br>
            4. Explore analytics to compare candidate performance.<br>
            5. Ask the chat page questions across the candidate pool.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="hs-card">', unsafe_allow_html=True)
    st.subheader("What’s Included")
    st.markdown(
        """
        - Resume and JD ingestion
        - Semantic ranking pipeline
        - Candidate dashboard with scoring breakdowns
        - Analytics and recommendation summaries
        - Candidate pool chat
        """
    )
    st.info("Use the sidebar to move between workflow steps.")
    st.markdown('</div>', unsafe_allow_html=True)
