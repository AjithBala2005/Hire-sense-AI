from fastapi import APIRouter, Depends, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.database import models
from backend.services.ranking_service import run_ranking_pipeline
from backend.services.export_service import generate_ranking_report_pdf

router = APIRouter()

class RankRequest(BaseModel):
    jd_id: int

@router.post("/run")
def trigger_ranking(req: RankRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # Create a new ranking session
    session = models.RankingSession(
        job_description_id=req.jd_id,
        status="running"
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    
    # Run the pipeline in the background
    background_tasks.add_task(run_ranking_pipeline, db, session.id)
    
    return {"message": "Ranking started", "session_id": session.id}

@router.get("/{session_id}")
def get_ranking_results(session_id: int, db: Session = Depends(get_db)):
    session = db.query(models.RankingSession).filter(models.RankingSession.id == session_id).first()
    if not session:
        return {"error": "Session not found"}
        
    scores = db.query(models.CandidateScore).filter(models.CandidateScore.session_id == session_id).order_by(models.CandidateScore.overall_score.desc()).all()
    
    results = []
    for score in scores:
        eval = db.query(models.LLMEvaluation).filter(
            models.LLMEvaluation.session_id == session_id,
            models.LLMEvaluation.candidate_id == score.candidate_id
        ).first()
        
        results.append({
            "candidate": score.candidate,
            "score": score,
            "evaluation": eval
        })
        
    return {
        "status": session.status,
        "results": results
    }

@router.get("/{session_id}/export")
def export_ranking_pdf(session_id: int, db: Session = Depends(get_db)):
    pdf_buffer = generate_ranking_report_pdf(db, session_id)
    return StreamingResponse(pdf_buffer, media_type="application/pdf", headers={"Content-Disposition": f"attachment; filename=ranking_{session_id}.pdf"})
