import os
import shutil
from fastapi import APIRouter, UploadFile, File, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from backend.database.database import get_db
from backend.database import models
from backend.parser.resume_parser import parse_resume

router = APIRouter()

UPLOAD_DIR = "data/resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_resumes(files: List[UploadFile] = File(...), db: Session = Depends(get_db)):
    uploaded_candidates = []
    
    for file in files:
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        parsed_data = parse_resume(file_path)
        
        candidate = models.Candidate(
            name=file.filename, # Fallback
            email=parsed_data.get("email"),
            phone=parsed_data.get("phone"),
            raw_text=parsed_data.get("raw_text"),
            file_path=file_path
        )
        db.add(candidate)
        db.commit()
        db.refresh(candidate)
        uploaded_candidates.append(candidate.id)
        
    return {"message": f"Successfully uploaded and parsed {len(uploaded_candidates)} resumes", "candidate_ids": uploaded_candidates}

@router.get("/")
def list_resumes(db: Session = Depends(get_db)):
    candidates = db.query(models.Candidate).all()
    return candidates

@router.get("/{candidate_id}")
def get_resume(candidate_id: int, db: Session = Depends(get_db)):
    return db.query(models.Candidate).filter(models.Candidate.id == candidate_id).first()
