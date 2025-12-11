from src.llm.groq_client import client


def summarize_with_groq(stories: list, query: str) -> str:
    """Generate a concise, factual summary of relevant stories."""

    if not stories:
        return "No matching news found."

    # Combine retrieved story data
    context = "\n\n".join(
        f"Title: {s['title']}\nContent: {s['content']}" for s in stories
    )

    prompt = f"""
You are a financial news analyst.
User Query: {query}

Summarize the following relevant news in a short, factual tone.
Include:
- Main event
- Expected market reaction
- Any mentioned stocks
- Confidence (High/Medium/Low)

News Context:
{context}

Return a single clear paragraph only.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )

    return response.choices[0].message.content
