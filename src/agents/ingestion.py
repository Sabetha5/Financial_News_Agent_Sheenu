import json
import glob
from pathlib import Path
from typing import Dict, List


def load_mock_articles(mocks_dir: str = "src/data/mocks") -> List[Dict]:
    """
    Load all JSON files from the mocks_dir and return them as a list of articles.
    Each JSON file should represent ONE article (like article1.json).
    """
    articles: List[Dict] = []

    # Build full path
    path = Path(mocks_dir)

    # Find all .json files
    for file_path in path.glob("*.json"):
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            articles.append(data)

    return articles


# Simple manual test: run this file directly
if __name__ == "__main__":
    loaded = load_mock_articles()
    print(f"Loaded {len(loaded)} articles")
    for article in loaded:
        print(f"- {article['id']}: {article['title']}")
