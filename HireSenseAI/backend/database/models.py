from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description_text = Column(Text)
    required_skills = Column(String) # Stored as JSON string or comma separated
    preferred_skills = Column(String)
    experience_years = Column(String)
    responsibilities = Column(Text)
    education = Column(String)
    domain = Column(String)
    seniority = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    rankings = relationship("RankingSession", back_populates="job_description")


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, index=True)
    phone = Column(String)
    skills = Column(String) # comma separated or JSON string
    experience_summary = Column(Text)
    projects = Column(Text)
    education = Column(Text)
    certifications = Column(Text)
    raw_text = Column(Text)
    file_path = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    scores = relationship("CandidateScore", back_populates="candidate")
    evaluations = relationship("LLMEvaluation", back_populates="candidate")


class RankingSession(Base):
    __tablename__ = "ranking_sessions"

    id = Column(Integer, primary_key=True, index=True)
    job_description_id = Column(Integer, ForeignKey("job_descriptions.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="completed") # 'running', 'completed', 'failed'

    job_description = relationship("JobDescription", back_populates="rankings")
    scores = relationship("CandidateScore", back_populates="session")
    evaluations = relationship("LLMEvaluation", back_populates="session")


class CandidateScore(Base):
    __tablename__ = "candidate_scores"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("ranking_sessions.id"))
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    
    overall_score = Column(Float)
    skill_match_score = Column(Float)
    project_match_score = Column(Float)
    experience_match_score = Column(Float)
    education_score = Column(Float)
    certification_score = Column(Float)
    soft_skills_score = Column(Float)

    session = relationship("RankingSession", back_populates="scores")
    candidate = relationship("Candidate", back_populates="scores")


class LLMEvaluation(Base):
    __tablename__ = "llm_evaluations"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("ranking_sessions.id"))
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    
    summary = Column(Text)
    suitability_reason = Column(Text)
    missing_skills = Column(Text)
    recommendation_badge = Column(String) # Highly Recommended, Recommended, Consider, Not Recommended
    interview_questions = Column(Text) # JSON string array
    ranking_explanation = Column(Text)

    session = relationship("RankingSession", back_populates="evaluations")
    candidate = relationship("Candidate", back_populates="evaluations")
