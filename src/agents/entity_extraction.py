import spacy
from typing import Dict, List

# Load spaCy model once (fast)
nlp = spacy.load("en_core_web_sm")


def extract_entities(text: str) -> Dict[str, List[str]]:
    """
    Extract key named entities from text using spaCy.
    Returns a dictionary of categorized entities.
    """

    doc = nlp(text)

    extracted = {
        "ORG": [],
        "PERSON": [],
        "GPE": [],
        "DATE": [],
        "MONEY": [],
        "EVENT": [],
    }

    for ent in doc.ents:
        if ent.label_ in extracted:
            extracted[ent.label_].append(ent.text)

    return extracted


# Manual test
if __name__ == "__main__":
    sample = "HDFC Bank reported profit on January 5 and investors reacted in Mumbai."
    print(extract_entities(sample))
