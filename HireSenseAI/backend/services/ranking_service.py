import json
from sqlalchemy.orm import Session
from backend.database import models
from backend.embeddings.embedder import Embedder
from backend.ranking.scorer import score_candidate_vs_jd, calculate_overall_score
from backend.services.llm_service import evaluate_candidate

def run_ranking_pipeline(db: Session, session_id: int):
    # Fetch session and JD
    ranking_session = db.query(models.RankingSession).filter(models.RankingSession.id == session_id).first()
    if not ranking_session:
        print("Session not found")
        return
        
    jd = ranking_session.job_description
    candidates = db.query(models.Candidate).all()
    
    if not candidates:
        print("No candidates to rank")
        ranking_session.status = "failed"
        db.commit()
        return
        
    embedder = Embedder()
    
    # 1. Embed JD
    jd_emb = embedder.get_embedding(jd.description_text)
    
    # 2. Process each candidate
    for candidate in candidates:
        # Check if already processed in this session
        existing_score = db.query(models.CandidateScore).filter(
            models.CandidateScore.session_id == session_id,
            models.CandidateScore.candidate_id == candidate.id
        ).first()
        
        if existing_score:
            continue
            
        candidate_emb = embedder.get_embedding(candidate.raw_text)
        
        # 3. Score
        sub_scores = score_candidate_vs_jd(candidate_emb, jd_emb, candidate.raw_text, jd.description_text)
        overall_score = calculate_overall_score(sub_scores)
        
        # Save score
        score_record = models.CandidateScore(
            session_id=session_id,
            candidate_id=candidate.id,
            overall_score=overall_score,
            skill_match_score=sub_scores["skill_match"],
            project_match_score=sub_scores["project_relevance"],
            experience_match_score=sub_scores["experience_match"],
            education_score=sub_scores["education"],
            certification_score=sub_scores["certifications"],
            soft_skills_score=sub_scores["soft_skills"]
        )
        db.add(score_record)
        
        # 4. LLM Evaluation
        llm_eval = evaluate_candidate(candidate.raw_text, jd.description_text)
        
        eval_record = models.LLMEvaluation(
            session_id=session_id,
            candidate_id=candidate.id,
            summary=llm_eval.get("summary", ""),
            suitability_reason=llm_eval.get("suitability_reason", ""),
            missing_skills=llm_eval.get("missing_skills", ""),
            recommendation_badge=llm_eval.get("recommendation_badge", "Consider"),
            interview_questions=json.dumps(llm_eval.get("interview_questions", [])),
            ranking_explanation=llm_eval.get("ranking_explanation", "")
        )
        db.add(eval_record)
        
    ranking_session.status = "completed"
    db.commit()
