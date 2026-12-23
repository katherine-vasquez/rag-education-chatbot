# Educational RAG Chatbot

An API that answers families' questions about a school using its own PDF documents. It finds the passage that best matches the meaning of a question, not just its words, and always says which document the answer came from.

Built with Python, FastAPI, and ChromaDB. Bright Harbor Preschool, the school in the sample documents, is fictional.

**Video:** [Demo on YouTube](https://www.youtube.com/watch?v=QmvxCd9Bcyo). It shows an earlier version of the project, with different documents.

## Example

```bash
curl -X POST http://localhost:8080/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "How much is after school care?"}'
```

```json
{
  "response": "The extended care program looks after children after class, from 12:30 PM to 5:30 PM. It includes rest time, outdoor play, and creative activities. It costs $240 per month, or $12 per hour for occasional use. Occasional use must be booked one day in advance.",
  "source": {
    "document": "family-handbook.pdf",
    "section": "EXTENDED CARE PROGRAM"
  }
}
```

The document never says "after school care". The match comes from meaning.

## How it works

```mermaid
flowchart LR
  PDF[PDF documents] --> Split[Split by section] --> Embed[Embeddings] --> DB[(ChromaDB)]
  Q[Question] --> API[FastAPI /chat] --> DB
  DB --> Check{Close enough?}
  Check -- Yes --> A[Passage and source]
  Check -- No --> N[Not in the documents]
```

1. `pypdf` extracts the text, which is split into sections by heading.
2. The `all-MiniLM-L6-v2` model turns each passage into an embedding. It runs locally, so no API key is needed.
3. ChromaDB finds the passage closest to the question.
4. If nothing is close enough, the API says so instead of guessing.

This project implements the retrieval half of RAG (retrieval-augmented generation). Answers are quoted from the documents, and no language model rewrites them.

## Getting started

You need Python 3.11 or later.

```bash
git clone https://github.com/katherine-vasquez/rag-education-chatbot.git
cd rag-education-chatbot/chatbot-service
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m backend.load_pdfs
uvicorn backend.main:app --port 8080
```

The first run downloads the embedding model (about 80 MB). Open http://localhost:8080/docs to try the API in your browser.

Or use Docker, from the root of the repository:

```bash
docker compose up --build
```

### Use your own documents

Put your PDFs in `chatbot-service/backend/data/pdfs` and run `python -m backend.load_pdfs` again. Lines written in capital letters are treated as section headings.

## API

| Method | Path | Description |
|---|---|---|
| POST | `/chat` | Answers a question of up to 500 characters |
| GET | `/healthz` | Health check |
| GET | `/docs` | Interactive documentation |

See [docs/endpoints.md](docs/endpoints.md) for responses and errors.

## Tests

From the root of the repository:

```bash
pip install -r chatbot-service/requirements-dev.txt
pytest
```

The tests index the sample PDFs with the real embedding model and check that questions find the right section. They also run on GitHub Actions.

## Project structure

```
chatbot-service/
  backend/
    main.py          API endpoints
    load_pdfs.py     Builds the search index
    rag/             PDF reading, search, and answers
    data/pdfs/       Sample documents
  scripts/           Creates the sample PDFs
docs/                Architecture, endpoints, and deployment
k8s/                 Basic Kubernetes manifests
tests/               API and retrieval tests
```

The `order-service`, `inventory-service`, `notification-service`, `shipment-service`, and `log-service` folders are a separate Kafka experiment. The chatbot does not use them.

## Limitations

- Each answer is one passage, so questions that need several sections get a partial answer.
- Some questions phrased very differently from the documents are not matched.
- The sample documents are in English, and the embedding model works best in English.

## Author

Katherine Vásquez · [GitHub](https://github.com/katherine-vasquez)
