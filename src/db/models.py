# src/db/models.py

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from src.db.database import Base


class Story(Base):
    __tablename__ = "stories"

    id = Column(Integer, primary_key=True, index=True)
    merged_title = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # one story → many articles
    articles = relationship("Article", back_populates="story")


class Article(Base):
    __tablename__ = "articles"

    id = Column(String, primary_key=True, index=True)  # e.g. "art1"
    title = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    source = Column(String, nullable=True)
    published_at = Column(String, nullable=True)  # keep as string for now
    url = Column(String, nullable=True)

    # link to Story
    story_id = Column(Integer, ForeignKey("stories.id"))
    story = relationship("Story", back_populates="articles")

    # JSON blobs stored as text
    entities_json = Column(Text, nullable=True)
    embedding_json = Column(Text, nullable=True)
    stock_impact = Column(Text, nullable=True)  # ← NEW: list of {ticker, confidence}
