"""Builds the search index. Run from chatbot-service: python -m backend.load_pdfs"""

from backend.rag.ingest import ingest

if __name__ == "__main__":
    print(f"Indexed {ingest()} passages")
