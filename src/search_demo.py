from src.db.vector_store import collection
from src.agents.embeddings import embed_text
import json


def search_news(query: str, n_results: int = 3):
    query_embedding = embed_text(query)

    results = collection.query(query_embeddings=[query_embedding], n_results=n_results)

    return results


if __name__ == "__main__":
    r = search_news("banking sector updates")
    print("\nSearch Results:")
    for i, title in enumerate(r["metadatas"][0]):
        print(f"{i+1}. {title['title']}  |  Stock impact: {title['stock_impact']}")
