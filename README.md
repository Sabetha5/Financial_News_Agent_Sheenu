Tradl AI — Financial News Insights
Overview
Tradl AI is a lightweight end‑to‑end system that:

Fetches financial news (live RSS + mock data)

Groups similar articles into stories

Stores processed data in SQLite and ChromaDB

Allows semantic search and LLM‑based answers using Groq

Provides a simple Streamlit UI for querying insights

How to Run the Project
1. Create Virtual Environment
Windows:

python -m venv .venv
.\.venv\Scripts\activate
2. Install Dependencies
pip install -r requirements.txt
3. Add API Keys
Create a .env file in the project root and add:

GROQ_API_KEY=your_key_here
CHROMA_PERSIST_DIR=chromadb_store
4. Run Ingestion (News → Database + Vector Store)
python -m src.run_ingestion_to_db
5. Start Backend API (FastAPI)
uvicorn src.api.main:app --reload
Open API documentation:

http://127.0.0.1:8000/docs

6. Start Streamlit UI
streamlit run src/ui/app.py
Features
Live + mock financial news ingestion

Story clustering

Vector search using embeddings

LLM‑generated summaries and analysis

Streamlit user interface

Stock impact + sentiment highlighting

Project Structure
src/
  agents/
  api/
  db/
  ui/
  run_ingestion_to_db.py
requirements.txt
.env.example
Notes
.env is required for Groq API

Database and ChromaDB files are created automatically

Codebase is modular and extendable

