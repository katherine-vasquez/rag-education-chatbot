# Architecture

The chatbot is one FastAPI service with an embedded ChromaDB database.

| Part | Responsibility |
|---|---|
| `backend/main.py` | Validates requests and returns answers |
| `backend/rag/qa_engine.py` | Decides whether the best passage is close enough to answer |
| `backend/rag/vector_db.py` | Stores and searches embeddings in ChromaDB |
| `backend/rag/ingest.py` | Indexes the PDF folder |
| `backend/rag/pdf_loader.py` | Extracts text and splits it by section |

## Decisions

- **Split by section.** A section usually covers one topic, so each answer stays complete and on topic. Sections over 700 characters are divided between sentences.
- **Distance limit.** Passages with a cosine distance above 0.65 are treated as unrelated. The value was chosen by comparing questions the sample documents answer with questions they do not. Review it when you change the documents.
- **Rebuild instead of update.** Loading the PDFs recreates the index, so removed documents do not leave old answers behind.
