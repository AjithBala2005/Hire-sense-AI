from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class CandidateBase(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: Optional[str] = None
    experience_summary: Optional[str] = None
    projects: Optional[str] = None
    education: Optional[str] = None
    certifications: Optional[str] = None
    file_path: Optional[str] = None

class CandidateCreate(CandidateBase):
    raw_text: str

class Candidate(CandidateBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class JobDescriptionBase(BaseModel):
    title: str
    description_text: str
    required_skills: Optional[str] = None
    preferred_skills: Optional[str] = None
    experience_years: Optional[str] = None
    responsibilities: Optional[str] = None
    education: Optional[str] = None
    domain: Optional[str] = None
    seniority: Optional[str] = None

class JobDescriptionCreate(JobDescriptionBase):
    pass

class JobDescription(JobDescriptionBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class CandidateScoreBase(BaseModel):
    overall_score: float
    skill_match_score: float
    project_match_score: float
    experience_match_score: float
    education_score: float
    certification_score: float
    soft_skills_score: float

class CandidateScore(CandidateScoreBase):
    id: int
    session_id: int
    candidate_id: int
    model_config = ConfigDict(from_attributes=True)

class LLMEvaluationBase(BaseModel):
    summary: str
    suitability_reason: str
    missing_skills: str
    recommendation_badge: str
    interview_questions: str # JSON array string
    ranking_explanation: str

class LLMEvaluation(LLMEvaluationBase):
    id: int
    session_id: int
    candidate_id: int
    model_config = ConfigDict(from_attributes=True)

class RankingSessionBase(BaseModel):
    job_description_id: int
    status: str

class RankingSession(RankingSessionBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
