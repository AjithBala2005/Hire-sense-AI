from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.database.database import get_db
from backend.database import models
from backend.embeddings.embedder import Embedder
import numpy as np
from backend.services.llm_service import get_llm, evaluate_candidate

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/")
def chat_with_resumes(req: ChatRequest, db: Session = Depends(get_db)):
    llm = get_llm()
    if not llm:
        return {"response": "LLM not configured. Cannot perform RAG."}
        
    candidates = db.query(models.Candidate).all()
    if not candidates:
        return {"response": "No resumes available to chat with."}
        
    # Super naive RAG for demonstration. 
    # Real implementation would use FAISS search to get top K contexts.
    embedder = Embedder()
    query_emb = embedder.get_embedding(req.query)
    
    # Calculate similarities on the fly for demo
    best_candidate = None
    best_sim = -1
    
    for candidate in candidates:
        if not candidate.raw_text:
            continue
        c_emb = embedder.get_embedding(candidate.raw_text)
        sim = np.dot(query_emb, c_emb) / (np.linalg.norm(query_emb) * np.linalg.norm(c_emb))
        if sim > best_sim:
            best_sim = sim
            best_candidate = candidate
            
    if best_candidate:
        context = best_candidate.raw_text[:2000] # truncate
        prompt = f"Answer the user query based on the following candidate resume context.\n\nContext: {context}\n\nQuery: {req.query}"
        try:
            response = llm.invoke(prompt)
            reply = response.content if hasattr(response, 'content') else str(response)
            return {"response": reply, "source": best_candidate.name}
        except Exception as e:
            return {"response": f"LLM error: {str(e)}"}
            
    return {"response": "Could not find relevant information."}
