import re
import numpy as np

# Weights
WEIGHTS = {
    "skill_match": 0.35,
    "project_relevance": 0.25,
    "experience_match": 0.20,
    "education": 0.10,
    "certifications": 0.05,
    "soft_skills": 0.05
}


def calculate_overall_score(scores: dict) -> float:
    """
    Calculates the overall score based on predefined weights.
    Scores should be between 0 and 100.
    """
    total = 0.0
    for key, weight in WEIGHTS.items():
        total += scores.get(key, 0.0) * weight
    return min(100.0, max(0.0, total))


def _token_set(text: str) -> set[str]:
    tokens = re.findall(r"[a-zA-Z0-9]+", text.lower())
    # remove very short tokens
    return set(t for t in tokens if len(t) > 2)


def _overlap_score(candidate_text: str, jd_text: str) -> float:
    jd_tokens = _token_set(jd_text)
    if not jd_tokens:
        return 0.0
    cand_tokens = _token_set(candidate_text)
    overlap = jd_tokens.intersection(cand_tokens)
    return float(len(overlap)) / float(len(jd_tokens)) * 100.0


def score_candidate_vs_jd(candidate_emb: np.ndarray, jd_emb: np.ndarray, candidate_text: str, jd_text: str) -> dict:
    """
    Deterministic scorer using cosine similarity and simple text heuristics.
    - Uses normalized embeddings (expected) to compute cosine similarity.
    - Derives project/experience/skill sub-scores from similarity and token overlap.
    - Uses lightweight heuristics for education, certifications, and soft skills.
    """
    # Safe cosine similarity
    denom = (np.linalg.norm(candidate_emb) * np.linalg.norm(jd_emb))
    if denom == 0:
        similarity = 0.0
    else:
        similarity = float(np.dot(candidate_emb, jd_emb) / denom)

    # clamp
    similarity = max(-1.0, min(1.0, similarity))
    base_score = max(0.0, similarity) * 100.0

    # token overlap is useful proxy for specific skill mentions
    overlap_pct = _overlap_score(candidate_text, jd_text)

    # Compose deterministic sub-scores
    skill_match = min(100.0, 0.7 * base_score + 0.3 * overlap_pct)
    project_relevance = min(100.0, 0.9 * base_score + 0.1 * overlap_pct)
    experience_match = min(100.0, base_score)

    # Education heuristic
    edu_score = 60.0
    if re.search(r"master|ms\b|phd|doctor", jd_text, re.I):
        edu_score = 80.0 if re.search(r"master|ms\b|phd|doctor", candidate_text, re.I) else 40.0
    elif re.search(r"bachelor|ba\b|bs\b", jd_text, re.I):
        edu_score = 75.0 if re.search(r"bachelor|ba\b|bs\b", candidate_text, re.I) else 50.0

    # Certifications heuristic
    certs_in_jd = bool(re.search(r"certif|cert\.|aws|gcp|azure|pmp|ccna", jd_text, re.I))
    certs_in_cand = bool(re.search(r"certif|cert\.|aws|gcp|azure|pmp|ccna", candidate_text, re.I))
    cert_score = 80.0 if certs_in_jd and certs_in_cand else (50.0 if certs_in_cand else 30.0)

    # Soft skills heuristic
    soft_keywords = [r"communication", r"team", r"leadership", r"collaborat", r"present"]
    soft_in_jd = any(re.search(k, jd_text, re.I) for k in soft_keywords)
    soft_in_cand = any(re.search(k, candidate_text, re.I) for k in soft_keywords)
    soft_score = 80.0 if soft_in_jd and soft_in_cand else (60.0 if soft_in_cand else 40.0)

    return {
        "skill_match": round(skill_match, 2),
        "project_relevance": round(project_relevance, 2),
        "experience_match": round(experience_match, 2),
        "education": round(edu_score, 2),
        "certifications": round(cert_score, 2),
        "soft_skills": round(soft_score, 2)
    }
