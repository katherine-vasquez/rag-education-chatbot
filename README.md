# 📘 Educational RAG Chatbot

AI-powered educational chatbot built with Retrieval-Augmented Generation (RAG) architecture for answering institutional questions using semantic search and vector databases.

---

# 🚀 Technologies Used

* FastAPI
* ChromaDB
* Sentence Transformers
* Python
* Docker
* Kubernetes
* Google Cloud Run
* GitHub Actions (CI/CD)
* Pytest

---

# 🧠 Project Description

This project implements a RAG (Retrieval-Augmented Generation) system capable of answering natural language questions based on institutional PDF documents.

The system:

* Loads PDF documents
* Splits documents into chunks
* Generates semantic embeddings
* Stores embeddings in a vector database
* Performs semantic similarity search
* Retrieves the most relevant context
* Generates contextual responses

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
```

### 📌 Architecture Explanation

The user sends a question to the `/chat` endpoint.

FastAPI receives the request.

The query is processed by the RAG engine.

ChromaDB performs semantic vector search.

The most relevant chunks are retrieved.

The final contextual response is generated and returned.

---

# 🧩 Components

* 📄 Document ingestion and chunking
* 🧠 RAG engine (`qa_engine`)
* 🔎 Vector database (ChromaDB)
* 🌐 REST API with FastAPI
* 🐳 Docker containerization
* ☸️ Kubernetes configuration
* 🔄 CI/CD with GitHub Actions

---

# ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

# 📥 Load Documents

```bash
python backend/load_pdfs.py
```

---

# ▶️ Run the Server

```bash
uvicorn backend.main:app --reload --port 5000
```

---

# 🌐 API Documentation

The backend API was developed using FastAPI and automatically documented using Swagger OpenAPI.

---

# 🔌 API Endpoints

## GET /

```json
{
  "status": "ok"
}
```

## POST /chat

### Request

```json
{
  "message": "What is the RIE educational program?"
}
```

### Response

```json
{
  "response": "The RIE program provides educational support and childcare services..."
}
```

---

# ☁️ Cloud Deployment

The application was deployed on Google Cloud Run for demonstration and portfolio purposes.

Deployment architecture, API documentation, and live functionality are showcased in the screenshots and technical demo video below.

---

# ☸️ Kubernetes

Basic Kubernetes configuration included in:

```text
k8s/
```

Includes:

* Deployment
* Service

---

# 🔄 CI/CD

The project uses GitHub Actions for automated deployment pipelines.

Workflow location:

```text
.github/workflows/deploy.yml
```

---

# 🧪 Testing

Unit tests were implemented using Pytest to validate critical API endpoints.

Example:

```bash
pytest
```

---

# 📄 Documentation

Available in:

```text
docs/
```

Includes:

* User stories
* API endpoints
* Architecture
* Deployment
* Kubernetes configuration
* System diagrams

---

# 📸 Project Demo

## Swagger OpenAPI Interface

Interactive FastAPI documentation with live endpoint testing using Swagger OpenAPI.

![Swagger UI](assets/1-swagger-ui.png)

---

## RAG Architecture Workflow

Semantic retrieval workflow showing the interaction between the API layer, RAG engine, vector database, embeddings, and generated responses.

![RAG Workflow](assets/2-rag-workflow.png)

---

## CI/CD Deployment Workflow

GitHub Actions workflow configured for automated deployment and cloud integration.

![CI/CD Workflow](assets/3-cicd-workflow1.png)

![CI/CD Workflow](assets/3-1-cicd-workflow2.png)

---

## Cloud Deployment on Google Cloud Run

Publicly deployed backend application running on Google Cloud Run with Swagger OpenAPI documentation.

![Cloud Deployment](assets/4-cloud-deployment.png)

---

## Semantic Retrieval & Chatbot Responses

Examples of contextual responses generated through Retrieval-Augmented Generation (RAG), semantic embeddings, and vector similarity search using ChromaDB.

![Chat Response](assets/5-1-chat-answers.png)

![Chat Response](assets/5-2-chat-answers.png)

![Chat Response](assets/5-3-chat-answers.png)

![Chat Response](assets/5-4-chat-answers.png)

![Chat Response](assets/5-5-chat-answers.png)

![Chat Response](assets/5-6-chat-answers.png)

---

# 🎥 Video Demo

Watch the full technical demonstration of the AI-powered Educational RAG Chatbot:

👉 [YouTube Technical Demo] https://www.youtube.com/watch?v=QmvxCd9Bcyo


The demo includes:

* FastAPI backend architecture
* Semantic retrieval workflow
* ChromaDB vector database integration
* Swagger OpenAPI testing
* Cloud deployment on Google Cloud Run
* CI/CD automation with GitHub Actions
* AI-oriented backend architecture
* Retrieval-Augmented Generation (RAG) pipeline

---

# 👨‍💻 Author

Katherine Vasquez
