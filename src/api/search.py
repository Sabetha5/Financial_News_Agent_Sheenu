from src.db.vector_store import collection
from src.agents.embeddings import embed_text


def search_news(query: str, n_results: int = 5):
    embedding = embed_text(query)

    results = collection.query(query_embeddings=[embedding], n_results=n_results)

    formatted = []

    for metadata, document in zip(results["metadatas"][0], results["documents"][0]):
        formatted.append(
            {
                "story_id": metadata["story_id"],
                "title": metadata["title"],
                "stock_impact": metadata["stock_impact"],
                "content": document,
            }
        )

    return formatted
