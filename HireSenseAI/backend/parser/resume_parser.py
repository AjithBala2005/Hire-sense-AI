import os
import re
import pdfplumber
import docx
from typing import Dict, Any

def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
    return text

def extract_text_from_docx(file_path: str) -> str:
    text = ""
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
    return text

def parse_resume(file_path: str) -> Dict[str, Any]:
    """
    Parses a resume and extracts text and basic structured info using regex/heuristics.
    For full semantic extraction, an LLM pass is recommended, but this serves as a baseline.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        text = extract_text_from_pdf(file_path)
    elif ext in [".docx", ".doc"]:
        text = extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}")
        
    # Basic regex extractors
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    
    emails = re.findall(email_pattern, text)
    phones = re.findall(phone_pattern, text)
    
    # In a fully-fledged system, we would use NLP (Spacy) or LangChain to extract name, skills etc.
    # Here we'll return the raw text and some basics, the LLM will do heavy lifting later if needed
    
    return {
        "email": emails[0] if emails else None,
        "phone": phones[0] if phones else None,
        "raw_text": text,
        # Placeholders for advanced extraction
        "name": "Candidate", # Real implementation: Spacy NER or LLM
        "skills": "",
        "experience_summary": "",
        "projects": "",
        "education": "",
        "certifications": ""
    }
