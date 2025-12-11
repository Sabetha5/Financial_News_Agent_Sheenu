# src/run_ingestion_to_db.py

import json
from typing import Dict

from src.agents.ingestion import load_mock_articles
from src.agents.live_news import fetch_live_news
from src.agents.entity_extraction import extract_entities
from src.agents.embeddings import embed_text
from src.agents.storage_indexing import InMemoryArticleStore
from src.agents.stock_impact import detect_stock_impact

from src.db.database import SessionLocal
from src.db import models
from src.db.vector_store import collection  # ChromaDB collection


def main():
    # 1) Load articles: mocks + live news
    mock_articles = load_mock_articles()
    live_articles = fetch_live_news(limit=10)

    articles = mock_articles + live_articles

    print(
        f"Loaded {len(mock_articles)} mock articles and {len(live_articles)} live articles"
    )
    print(f"Total articles: {len(articles)}")

    # 2) Run in‑memory pipeline: entities + stock impact + embeddings + story_id
    store = InMemoryArticleStore()

    for art in articles:
        # a) extract entities with spaCy
        entities = extract_entities(art["body"])
        art["entities"] = entities

        # b) simple stock impact detection
        impact = detect_stock_impact(entities)
        art["stock_impact"] = impact

        # c) create embedding from title + body
        text_for_embedding = art["title"] + " " + art["body"]
        embedding = embed_text(text_for_embedding)

        # d) deduplicate into stories and store embedding
        store.add_article_with_embedding(art, embedding)

    # 3) Save results into SQLite using SQLAlchemy
    db = SessionLocal()

    # cache so we don't create the same Story object twice
    story_cache: Dict[int, models.Story] = {}

    try:
        # --- write stories + articles into SQLite ---
        for art in store.list_articles():
            story_id = art["story_id"]

            # get or create Story row
            story_obj = story_cache.get(story_id)
            if story_obj is None:
                story_obj = db.query(models.Story).filter_by(id=story_id).first()

                if story_obj is None:
                    story_obj = models.Story(
                        id=story_id,
                        merged_title=art["title"],  # simple choice for now
                    )
                    db.add(story_obj)

                story_cache[story_id] = story_obj

            # avoid inserting duplicate Article on re‑runs
            existing_article = db.query(models.Article).filter_by(id=art["id"]).first()
            if existing_article:
                continue

            article_obj = models.Article(
                id=art["id"],
                title=art["title"],
                body=art["body"],
                source=art.get("source"),
                published_at=art.get("published_at"),
                url=art.get("url"),
                story=story_obj,
                entities_json=json.dumps(art.get("entities", {})),
                embedding_json=json.dumps(art.get("embedding", [])),
                stock_impact=json.dumps(art.get("stock_impact", [])),
            )

            db.add(article_obj)

        db.commit()
        print("Saved articles and stories into SQLite.\n")

        # 4) Sync embeddings into ChromaDB for semantic search
        for art in store.list_articles():
            vector_id = f"story_{art['story_id']}"

            # Check if this story vector is already in Chroma
            existing = collection.get(ids=[vector_id])
            if not existing["ids"]:
                collection.add(
                    ids=[vector_id],
                    embeddings=[art.get("embedding", [])],
                    metadatas=[
                        {
                            "story_id": art["story_id"],
                            "title": art["title"],
                            "stock_impact": json.dumps(art.get("stock_impact", [])),
                        }
                    ],
                    documents=[art["body"]],
                )

        print("Synced embeddings to ChromaDB.\n")

        # quick check: print stories from DB
        print("Stories in DB:")
        for s in db.query(models.Story).all():
            print(f"- Story {s.id}: {s.merged_title} (articles: {len(s.articles)})")

    finally:
        db.close()


if __name__ == "__main__":
    main()
