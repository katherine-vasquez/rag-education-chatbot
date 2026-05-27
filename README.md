# 📘 Educational RAG Chatbot

AI-powered educational chatbot built with Retrieval-Augmented Generation (RAG) architecture for answering institutional questions using semantic search and vector databases.

---

# 🚀 Technologies Used

- FastAPI
- ChromaDB
- Sentence Transformers
- Python
- Docker
- Kubernetes
- Google Cloud Run
- GitHub Actions (CI/CD)
- Pytest

---

# 🧠 Project Description

This project implements a RAG (Retrieval-Augmented Generation) system capable of answering natural language questions based on institutional PDF documents.

The system:

- Loads PDF documents
- Splits documents into chunks
- Generates semantic embeddings
- Stores embeddings in a vector database
- Performs semantic similarity search
- Retrieves the most relevant context
- Generates contextual responses

---

# 🧠 Machine Learning & Deep Learning

The chatbot uses Sentence Transformers models based on Deep Learning neural networks to generate semantic embeddings from documents.

This allows intelligent contextual retrieval using vector similarity instead of keyword matching.

---

# 🏗️ System Architecture

## 🔄 General Workflow

```text
User
   ↓
POST /chat (FastAPI)
   ↓
qa_engine (RAG logic)
   ↓
vector_db (ChromaDB)
   ↓
Embeddings + semantic retrieval
   ↓
Generated response
   ↓
User
📌 Architecture Explanation
The user sends a question to the /chat endpoint.
FastAPI receives the request.
The query is processed by the RAG engine.
ChromaDB performs semantic vector search.
The most relevant chunks are retrieved.
The final contextual response is generated and returned.
🧩 Components
📄 Document ingestion and chunking
🧠 RAG engine (qa_engine)
🔎 Vector database (ChromaDB)
🌐 REST API with FastAPI
🐳 Docker containerization
☸️ Kubernetes configuration
🔄 CI/CD with GitHub Actions
⚠️ Microservices Note

The repository includes multiple services (inventory, order, shipment, etc.) as part of a scalable microservices-oriented architecture prepared for future expansion.

Currently, the active workflow corresponds to the RAG chatbot service.

⚙️ Installation
pip install -r requirements.txt
📥 Load Documents
python backend/load_pdfs.py
▶️ Run the Server
uvicorn backend.main:app --reload --port 5000
🌐 API Documentation

Open in browser:

🔌 API Endpoints
GET /
{
  "status": "ok"
}
POST /chat
Request
{
  "message": "What is the RIE educational program?"
}
Response
{
  "response": "The RIE program provides educational support and childcare services..."
}
☁️ Cloud Deployment

The application is deployed on Google Cloud Run:

👉https://rag-education-chatbot-272872704725.europe-west1.run.app

☸️ Kubernetes

Basic Kubernetes configuration included in:

k8s/

Includes:

Deployment
Service
🔄 CI/CD

The project uses GitHub Actions for automated deployment pipelines.

Workflow location:

.github/workflows/deploy.yml
🧪 Testing

Unit tests were implemented using Pytest to validate critical API endpoints.

Example:

pytest
📄 Documentation

Available in:

docs/

Includes:

User stories
API endpoints
Architecture
Deployment
Kubernetes configuration
System diagrams
📌 Live Demo

Swagger / OpenAPI Documentation:

👉https://rag-education-chatbot-272872704725.europe-west1.run.app/docs?utm_source=chatgpt.com#/default/home__get

👨‍💻 Author
Katherine Vasquez
