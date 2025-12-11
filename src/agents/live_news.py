# src/agents/live_news.py

import feedparser
from typing import List, Dict

# You can change this later to other feeds (NIFTY, global, sectors, etc.)
YAHOO_FINANCE_RSS = "https://finance.yahoo.com/news/rss"


def fetch_live_news(limit: int = 10) -> List[Dict]:
    """
    Fetch latest financial news from Yahoo Finance RSS.
    Convert each item into the same format as our mock articles.
    """
    feed = feedparser.parse(YAHOO_FINANCE_RSS)

    articles: List[Dict] = []

    for i, entry in enumerate(feed.entries[:limit]):
        article = {
            "id": f"live_{i}",  # unique id for live articles
            "title": entry.get("title", "No title"),
            "body": entry.get("summary", "") or entry.get("title", ""),
            "source": "Yahoo Finance",
            "published_at": entry.get("published", ""),
            "url": entry.get("link", ""),
        }
        articles.append(article)

    return articles


if __name__ == "__main__":
    news = fetch_live_news(limit=3)
    for n in news:
        print(n["title"], "->", n["url"])
