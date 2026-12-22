import os
from functools import lru_cache
from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

COLLECTION = "documents"
DEFAULT_PATH = Path(__file__).resolve().parents[1] / "chroma_db"


@lru_cache(maxsize=1)
def get_client():
    return chromadb.PersistentClient(path=os.getenv("CHROMA_PATH", str(DEFAULT_PATH)))


def get_collection():
    # The default embedding function runs all-MiniLM-L6-v2 locally with ONNX.
    return get_client().get_or_create_collection(
        name=COLLECTION,
        embedding_function=DefaultEmbeddingFunction(),
        configuration={"hnsw": {"space": "cosine"}},
    )


def replace_documents(records):
    """Rebuilds the collection, so removed documents do not stay in the index."""
    if any(c.name == COLLECTION for c in get_client().list_collections()):
        get_client().delete_collection(COLLECTION)

    get_collection().add(
        ids=[f"{r['document']}-{i}" for i, r in enumerate(records)],
        # The heading is embedded with the text because it often names the topic.
        documents=[f"{r['section']}\n{r['text']}".strip() for r in records],
        metadatas=records,
    )


def search(query, limit=3):
    """Returns the closest passages, best first. Distance 0 means identical."""
    result = get_collection().query(query_texts=[query], n_results=limit)
    return [
        {**metadata, "distance": distance}
        for metadata, distance in zip(result["metadatas"][0], result["distances"][0])
    ]
