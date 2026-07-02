from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.database import models
from backend.parser.jd_parser import parse_jd

router = APIRouter()

class JDPaste(BaseModel):
    title: str
    text: str

@router.post("/paste")
def paste_job(jd: JDPaste, db: Session = Depends(get_db)):
    parsed_data = parse_jd(jd.text)
    
    job_desc = models.JobDescription(
        title=jd.title,
        description_text=parsed_data.get("description_text"),
    )
    db.add(job_desc)
    db.commit()
    db.refresh(job_desc)
    
    return {"message": "Job description saved", "jd_id": job_desc.id}

@router.get("/")
def list_jobs(db: Session = Depends(get_db)):
    return db.query(models.JobDescription).all()

@router.get("/{jd_id}")
def get_job(jd_id: int, db: Session = Depends(get_db)):
    return db.query(models.JobDescription).filter(models.JobDescription.id == jd_id).first()
