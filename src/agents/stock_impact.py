import json
from typing import Dict, List

from pathlib import Path


# Load company → stock mapping
STOCK_DATA_PATH = Path("src/data/stocks.json")
STOCK_MAP = json.loads(STOCK_DATA_PATH.read_text())


def detect_stock_impact(entities: Dict[str, List[str]]) -> List[Dict]:
    """
    Matches detected ORG/person names to stock tickers.
    Returns list of affected tickers with confidence score.
    """

    results = []

    # Check ORG entities first
    for org in entities.get("ORG", []):
        # Fuzzy match (lowercase starts‑with match)
        for company, ticker in STOCK_MAP.items():
            if org.lower() in company.lower():
                results.append({"ticker": ticker, "confidence": 0.95})

    return results


if __name__ == "__main__":
    print(detect_stock_impact({"ORG": ["HDFC Bank"]}))
