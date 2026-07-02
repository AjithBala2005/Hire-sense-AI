from langchain.prompts import PromptTemplate

EVALUATION_PROMPT = PromptTemplate(
    input_variables=["candidate_text", "jd_text"],
    template="""
    You are an expert technical recruiter and AI Solution Architect.
    
    Evaluate the following candidate against the provided job description.
    
    Job Description:
    {jd_text}
    
    Candidate Resume:
    {candidate_text}
    
    Provide your evaluation in strict JSON format with the following keys:
    - "summary": A brief 2-sentence summary of the candidate.
    - "suitability_reason": Why is this candidate suitable (or not) for the role?
    - "missing_skills": What key skills required by the JD are missing from the resume?
    - "recommendation_badge": Choose exactly one: "Highly Recommended", "Recommended", "Consider", "Not Recommended".
    - "interview_questions": A list of 5 technical/behavioral interview questions tailored to the candidate's gaps or strengths.
    - "ranking_explanation": A 1-sentence explanation of their overall fit.
    
    Output strictly valid JSON. Do not include markdown blocks like ```json ... ```.
    """
)
