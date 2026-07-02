import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

# Load model based on env variable, default to all-MiniLM-L6-v2
MODEL_NAME = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

class Embedder:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Embedder, cls).__new__(cls)
            print(f"Loading embedding model: {MODEL_NAME}...")
            cls._instance.model = SentenceTransformer(MODEL_NAME)
            print("Model loaded successfully.")
        return cls._instance

    def get_embedding(self, text: str) -> np.ndarray:
        """Returns the embedding for a single text string."""
        return self.model.encode(text, normalize_embeddings=True)

    def get_embeddings(self, texts: list[str]) -> np.ndarray:
        """Returns embeddings for a list of text strings."""
        return self.model.encode(texts, normalize_embeddings=True)

def create_faiss_index(dimension: int = 384) -> faiss.IndexFlatIP:
    """
    Creates a FAISS index. We use IndexFlatIP for Cosine Similarity 
    since embeddings are normalized.
    """
    return faiss.IndexFlatIP(dimension)

def add_to_index(index: faiss.Index, embeddings: np.ndarray):
    """Adds embeddings to a FAISS index."""
    index.add(embeddings)
    return index

def search_index(index: faiss.Index, query_embedding: np.ndarray, top_k: int = 5):
    """Searches the index for the top_k most similar embeddings."""
    distances, indices = index.search(np.array([query_embedding]), top_k)
    return distances[0], indices[0]
