# src/agents/storage_indexing.py

from typing import Dict, List, Optional
import math


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """
    Compute cosine similarity between two vectors.
    Returns a value between -1 and 1 (we expect ~0–1).
    """
    if not vec1 or not vec2:
        return 0.0

    dot = 0.0
    norm1 = 0.0
    norm2 = 0.0

    for a, b in zip(vec1, vec2):
        dot += a * b
        norm1 += a * a
        norm2 += b * b

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot / (math.sqrt(norm1) * math.sqrt(norm2))


class InMemoryArticleStore:
    """
    Temporary storage with simple deduplication based on embeddings.
    Later we can plug in a real DB + vector DB, but logic stays similar.
    """

    def __init__(self) -> None:
        self._articles: List[Dict] = []
        self._next_story_id: int = 1

    def _assign_story_id(
        self,
        embedding: List[float],
        similarity_threshold: float = 0.85,
    ) -> int:
        """
        Compare this article embedding with existing ones.
        If a similar article exists (similarity >= threshold),
        reuse its story_id, else create a new one.
        """
        best_story_id: Optional[int] = None
        best_sim = 0.0

        for art in self._articles:
            other_emb = art.get("embedding")
            if other_emb is None:
                continue

            sim = cosine_similarity(embedding, other_emb)
            if sim > best_sim:
                best_sim = sim
                best_story_id = art["story_id"]

        if best_story_id is not None and best_sim >= similarity_threshold:
            return best_story_id

        # otherwise create new story
        story_id = self._next_story_id
        self._next_story_id += 1
        return story_id

    def add_article_with_embedding(
        self,
        article: Dict,
        embedding: List[float],
        similarity_threshold: float = 0.75,
    ) -> Dict:
        """
        Add an article, deduplicate it into a story, and store embedding.
        Returns the stored article (with story_id and embedding added).
        """
        story_id = self._assign_story_id(embedding, similarity_threshold)

        stored = dict(article)  # shallow copy
        stored["story_id"] = story_id
        stored["embedding"] = embedding

        self._articles.append(stored)
        return stored

    def list_articles(self) -> List[Dict]:
        return self._articles
