import streamlit as st


def apply_theme() -> None:
    """Inject a consistent visual theme for the Streamlit frontend."""
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #f5f7fa;
    --panel: #ffffff;
    --ink: #0f172a;
    --muted: #475569;
    --accent: #0ea5e9;
    --accent-2: #14b8a6;
    --ring: rgba(14, 165, 233, 0.25);
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.stApp {
    background:
        radial-gradient(1100px 360px at 100% -8%, rgba(20, 184, 166, 0.08), transparent 70%),
        radial-gradient(900px 300px at -12% -8%, rgba(14, 165, 233, 0.08), transparent 70%),
        var(--bg);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}

.hs-hero {
    background: linear-gradient(125deg, #0f172a 0%, #164e63 55%, #0e7490 100%);
    color: #e2e8f0;
    border-radius: 18px;
    padding: 1.1rem 1.3rem;
    box-shadow: 0 18px 40px rgba(2, 8, 23, 0.18);
    margin: 0.15rem 0 1rem 0;
}

.hs-hero h2 {
    margin: 0 0 0.3rem 0;
    font-size: 1.45rem;
    line-height: 1.15;
}

.hs-hero p {
    margin: 0;
    color: #cbd5e1;
    font-size: 0.95rem;
}

.hs-card {
    background: var(--panel);
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 0.9rem 1rem;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.06);
}

.hs-chip-row {
    display: flex;
    gap: 0.55rem;
    flex-wrap: wrap;
    margin: 0.8rem 0 0.3rem;
}

.hs-chip {
    background: #ecfeff;
    color: #0f766e;
    border: 1px solid #99f6e4;
    font-size: 0.8rem;
    font-weight: 600;
    border-radius: 999px;
    padding: 0.28rem 0.65rem;
}

.stButton > button, .stDownloadButton > button {
    border-radius: 10px;
    border: 1px solid #bae6fd;
    background: linear-gradient(180deg, #f0f9ff, #e0f2fe);
    color: #0c4a6e;
    font-weight: 600;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    border-color: #7dd3fc;
    box-shadow: 0 0 0 0.2rem var(--ring);
}

[data-baseweb="select"] > div, .stTextInput > div > div > input, .stTextArea textarea {
    border-radius: 10px !important;
}

[data-testid="stMetricValue"] {
    color: var(--ink);
}

@media (max-width: 900px) {
    .hs-hero h2 {
        font-size: 1.2rem;
    }
}
</style>
        """,
        unsafe_allow_html=True,
    )


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
<div class="hs-hero">
  <h2>{title}</h2>
  <p>{subtitle}</p>
</div>
        """,
        unsafe_allow_html=True,
    )


def chips(items: list[str]) -> None:
    html = "".join([f'<span class="hs-chip">{item}</span>' for item in items])
    st.markdown(f'<div class="hs-chip-row">{html}</div>', unsafe_allow_html=True)
