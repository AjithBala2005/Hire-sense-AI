import io
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy.orm import Session
from backend.database import models

def generate_ranking_report_pdf(db: Session, session_id: int) -> io.BytesIO:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    session = db.query(models.RankingSession).filter(models.RankingSession.id == session_id).first()
    if not session:
        c.drawString(100, height - 100, "Session not found.")
        c.save()
        buffer.seek(0)
        return buffer
        
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, f"HireSense AI Ranking Report (Session {session_id})")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 70, f"Job Description: {session.job_description.title}")
    
    scores = db.query(models.CandidateScore).filter(models.CandidateScore.session_id == session_id).order_by(models.CandidateScore.overall_score.desc()).all()
    
    y = height - 120
    for idx, score in enumerate(scores):
        if y < 50:
            c.showPage()
            y = height - 50
            
        candidate = score.candidate
        eval = db.query(models.LLMEvaluation).filter(
            models.LLMEvaluation.session_id == session_id,
            models.LLMEvaluation.candidate_id == candidate.id
        ).first()
        
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, f"{idx+1}. {candidate.name} - Score: {score.overall_score:.2f}")
        y -= 20
        c.setFont("Helvetica", 10)
        c.drawString(70, y, f"Email: {candidate.email} | Phone: {candidate.phone}")
        y -= 20
        badge = eval.recommendation_badge if eval else "N/A"
        c.drawString(70, y, f"Recommendation: {badge}")
        y -= 30
        
    c.save()
    buffer.seek(0)
    return buffer
