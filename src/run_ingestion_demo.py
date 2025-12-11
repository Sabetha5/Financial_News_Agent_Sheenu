# src/run_ingestion_demo.py

from src.agents.ingestion import load_mock_articles
from src.agents.storage_indexing import InMemoryArticleStore
from src.agents.entity_extraction import extract_entities
from src.agents.embeddings import embed_text


def main():
    articles = load_mock_articles()
    print(f"Loaded {len(articles)} articles from mocks")

    store = InMemoryArticleStore()

    for art in articles:
        # 1) Extract entities
        entities = extract_entities(art["body"])
        art["entities"] = entities

        # 2) Build text to embed (title + body)
        text_for_embedding = art["title"] + " " + art["body"]
        embedding = embed_text(text_for_embedding)

        # 3) Store article with deduplication
        stored = store.add_article_with_embedding(art, embedding)

        print(f"\nStored article {stored['id']}: {stored['title']}")
        print(f"  story_id: {stored['story_id']}")
        print(f"  entities: {stored['entities']}")

    print("\nAll stored articles:")
    for a in store.list_articles():
        print(f"- {a['id']} -> story_id={a['story_id']}")


if __name__ == "__main__":
    main()
