import chromadb
from chromadb.config import Settings

# Create a local persistent Chroma client in folder "chromadb_store"
chroma_client = chromadb.PersistentClient(
    path="chromadb_store",
    settings=Settings(),  # default settings are fine
)

# Create or load a collection for our news embeddings
collection = chroma_client.get_or_create_collection(
    name="news_embeddings",
    metadata={"hnsw:space": "cosine"},  # use cosine similarity
)
