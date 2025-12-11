import streamlit as st
import requests
import json
from collections import Counter
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("📊 Tradl AI — Financial News Assistant")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")

news_source = st.sidebar.selectbox(
    "News source",
    ["Any", "Yahoo Finance", "Mock Data"],
)

sector = st.sidebar.selectbox(
    "Sector (for query context)",
    ["Any", "Banking", "Technology", "Automobile", "Energy", "General"],
)

company = st.sidebar.selectbox(
    "Company (for query context)",
    ["Any", "HDFC Bank", "ICICI Bank", "Axis Bank", "Tata Motors", "Reliance"],
)

st.write("Ask about a company, stock or financial event:")
query = st.text_input("Your question")

# -------------------------------
# Main button
# -------------------------------
if st.button("Search & Analyze"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        # Build enriched query using filters (no backend changes needed)
        extra_parts = []
        if sector != "Any":
            extra_parts.append(f"sector: {sector}")
        if company != "Any":
            extra_parts.append(f"company: {company}")
        if news_source != "Any":
            extra_parts.append(f"source: {news_source}")

        full_query = query + " " + " ".join(extra_parts)

        st.info(f"Using query: **{full_query}**")

        with st.spinner("Thinking..."):
            try:
                # 1) Call /ask for summarized answer
                ask_resp = requests.get(f"{API_URL}/ask", params={"q": full_query})
                ask_data = ask_resp.json()

                # 2) Call /search for raw matching stories (for charts)
                search_resp = requests.get(
                    f"{API_URL}/search", params={"q": full_query}
                )
                search_data = search_resp.json()  # list of dicts

                # -------------------------------
                # Summary section
                # -------------------------------
                st.subheader("📌 Summary")
                if "summary" in ask_data:
                    st.write(ask_data["summary"])
                else:
                    st.error("Unexpected response from /ask endpoint.")
                    st.json(ask_data)

                st.write(f"🔍 Matches found: **{len(search_data)}**")

                # -------------------------------
                # Analytics / Charts
                # -------------------------------
                if search_data:
                    st.markdown("---")
                    st.subheader("📊 Analytics")

                    # ---- Top impacted stocks (from stock_impact) ----
                    ticker_counts = Counter()

                    for item in search_data:
                        stock_impact_raw = item.get("stock_impact", "[]")
                        try:
                            impact_list = json.loads(stock_impact_raw)
                        except Exception:
                            impact_list = []

                        for impact in impact_list:
                            ticker = impact.get("ticker")
                            if ticker:
                                ticker_counts[ticker] += 1

                    st.markdown("### 🏦 Top Impacted Stocks (by mentions)")
                    if ticker_counts:
                        tickers, counts = zip(*ticker_counts.most_common())
                        df = pd.DataFrame(
                            {
                                "ticker": tickers,
                                "mentions": counts,
                            }
                        ).set_index("ticker")

                        st.bar_chart(df["mentions"])
                    else:
                        st.info("No stock impact data available for these results.")

                    # ---- Sentiment direction (simple keyword-based heuristic) ----
                    def simple_sentiment(text: str) -> str:
                        text_low = text.lower()
                        positive_words = [
                            "rise",
                            "gain",
                            "up",
                            "surge",
                            "profit",
                            "beat",
                        ]
                        negative_words = [
                            "fall",
                            "down",
                            "loss",
                            "drop",
                            "decline",
                            "miss",
                        ]

                        if any(w in text_low for w in positive_words):
                            return "Positive"
                        if any(w in text_low for w in negative_words):
                            return "Negative"
                        return "Neutral"

                    sentiment_counts = Counter()
                    for item in search_data:
                        content = item.get("content", "") or item.get("title", "")
                        s = simple_sentiment(content)
                        sentiment_counts[s] += 1

                    st.markdown("### 😊 Sentiment Direction (rough heuristic)")
                    if sentiment_counts:
                        labels, vals = zip(*sentiment_counts.items())
                        sent_df = pd.DataFrame(
                            {
                                "sentiment": labels,
                                "count": vals,
                            }
                        ).set_index("sentiment")

                        st.bar_chart(sent_df["count"])
                    else:
                        st.info("No content available to compute sentiment.")

                    # ---- Matching stories list ----
                    st.markdown("### 📚 Matching Stories")
                    for item in search_data:
                        st.write(f"**Story {item['story_id']}** — {item['title']}")

                else:
                    st.info("No matching stories found for this query.")

            except Exception as e:
                st.error(f"Error contacting API: {e}")

st.markdown("---")
st.caption("Powered by Sabetha Sheenu Soosai🌚")
