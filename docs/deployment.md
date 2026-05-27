# ☁️ Cloud Deployment

## 🧠 General Description

The system is deployed on Google Cloud Run, enabling automatic scalability and high availability.

---

## 🧩 Components

- Cloud Run → FastAPI API
- GitHub → Version control
- GitHub Actions → CI/CD
- ChromaDB → Vector database

---

## 🔄 Deployment Flow

```text
Developer (git push)
        ↓
GitHub Repository
        ↓
GitHub Actions (CI/CD)
        ↓
Google Cloud Run (automatic deployment)
        ↓
End User (API consumer)
