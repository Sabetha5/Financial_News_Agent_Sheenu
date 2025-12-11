# src/api/main.py

from fastapi import FastAPI, Query, HTTPException

from src.api.database_access import list_all_stories, get_story_details
from src.api.search import search_news
from src.agents.summarizer import summarize_with_groq

# ✅ Make sure app is defined BEFORE any @app.get routes
app = FastAPI(title="Tradl AI API", version="1.0")


@app.get("/")
def home():
    return {"message": "Tradl AI Backend Running 🚀"}


@app.get("/stories")
def list_stories():
    stories = list_all_stories()
    return stories


@app.get("/story/{story_id}")
def get_story(story_id: int):
    story = get_story_details(story_id)
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    return story


@app.get("/search")
def search(q: str = Query(..., description="Query terms for semantic search")):
    return search_news(q)


@app.get("/ask")
def ask(q: str = Query(..., description="Ask a finance question")):
    results = search_news(q)
    answer = summarize_with_groq(results, q)
    return {
        "query": q,
        "matches": len(results),
        "summary": answer,
    }
