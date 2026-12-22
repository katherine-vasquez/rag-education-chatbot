# Endpoints

## POST /chat

Request:

```json
{ "message": "When can new families enroll?" }
```

| Status | Meaning |
|---|---|
| 200 | Answered, or the documents do not contain the answer |
| 422 | The message is empty or longer than 500 characters |
| 503 | The search index is not available |

When the documents do not contain the answer:

```json
{ "response": "I could not find that in the documents.", "source": null }
```

## GET /healthz

Returns `{ "status": "ok" }`.
