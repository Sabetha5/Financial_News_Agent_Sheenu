# src/agents/embeddings.py

from typing import List
from sentence_transformers import SentenceTransformer

# Load model once
_model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text: str) -> List[float]:
    """
    Turn text into a numeric vector (embedding).
    """
    embedding = _model.encode(text, normalize_embeddings=True)
    # Convert numpy array -> normal Python list (easier to store)
    return embedding.tolist()
