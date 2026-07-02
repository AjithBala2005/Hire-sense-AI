# HireSense AI

An AI-powered Candidate Ranking System that ranks resumes based on actual job fit instead of simple keyword matching. Built with FastAPI, Streamlit, LangChain, Sentence Transformers, and FAISS.

## Features

- Parse resumes (PDF/DOCX) and Job Descriptions
- Extract structured data (skills, experience, education)
- Semantic matching using `all-MiniLM-L6-v2` and FAISS vector search
- Weighted scoring engine based on multiple criteria
- Explainable AI with LLMs (OpenAI / Gemini)
- Streamlit dashboard for visualizing candidates, scores, and missing skills
- Export ranking reports

## Setup Instructions

1. **Clone the repository** (if not already done)
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Mac/Linux
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables:**
   - Copy `.env.example` to `.env`
   - Add your API keys (e.g., `OPENAI_API_KEY` or `GOOGLE_API_KEY`)

## Running the Application

You can launch both the backend and frontend simultaneously with:

```bash
python app.py
```

Alternatively, you can run them separately:
- Backend: `uvicorn backend.api.main:app --reload`
- Frontend: `streamlit run frontend/app.py`

## Structure
- `backend/`: FastAPI API, parsers, embeddings, scorers, LLM integrations
- `frontend/`: Streamlit app, components, pages
- `data/`: Sample files, FAISS indices
