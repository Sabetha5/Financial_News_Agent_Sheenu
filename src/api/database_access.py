# src/api/database_access.py

from src.db.database import SessionLocal
from src.db import models


def list_all_stories():
    """
    Return plain Python dicts for stories (no ORM objects),
    so FastAPI won't try to lazy-load relationships after the
    database session is closed.
    """
    db = SessionLocal()
    try:
        stories = db.query(models.Story).all()
        result = []
        for s in stories:
            result.append(
                {
                    "id": s.id,
                    "title": s.merged_title,
                    "article_count": len(s.articles),
                }
            )
        return result
    finally:
        db.close()


def get_story_details(story_id: int):
    """
    Return a single story as a plain dict with its articles.
    """
    db = SessionLocal()
    try:
        s = db.query(models.Story).filter_by(id=story_id).first()
        if not s:
            return None

        return {
            "id": s.id,
            "title": s.merged_title,
            "articles": [
                {
                    "id": a.id,
                    "title": a.title,
                    "source": a.source,
                }
                for a in s.articles
            ],
        }
    finally:
        db.close()
