from .vector_db import search

# Passages farther than this are treated as unrelated to the question.
MAX_DISTANCE = 0.65

NOT_FOUND = "I could not find that in the documents."


def get_answer(question):
    """Answers with the passage that best matches the question, and its source."""
    best = next(iter(search(question, limit=1)), None)

    if best is None or best["distance"] > MAX_DISTANCE:
        return {"response": NOT_FOUND, "source": None}

    return {
        "response": best["text"],
        "source": {"document": best["document"], "section": best["section"]},
    }
