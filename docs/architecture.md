# 🏗️ System Architecture

## General Description

The system is based on a lightweight microservices-oriented architecture deployed in the cloud.

## Components

- Client (Swagger UI / Future Frontend)
- Backend API (FastAPI)
- RAG Engine (qa_engine)
- Vector Database (ChromaDB)
- Cloud Infrastructure (Google Cloud Run)

## Request Flow

1. The user sends a question to the `/chat` endpoint
2. FastAPI receives the request
3. The system evaluates:
   - direct logic (pricing, services)
   - or RAG retrieval
4. RAG searches in ChromaDB
5. The most relevant chunk is selected
6. The response is returned to the user

## Diagram (text)

User  
↓  
FastAPI (/chat)  
↓  
qa_engine  
↓  
vector_db (ChromaDB)  
↓  
Response  

## Architecture Type

- Serverless microservice
- RAG (Retrieval-Augmented Generation)
- REST API
