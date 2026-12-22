import pytest
from fastapi.testclient import TestClient

from backend import main
from backend.main import app
from backend.rag import vector_db
from backend.rag.ingest import ingest
from backend.rag.pdf_loader import split_text
from backend.rag.qa_engine import NOT_FOUND

client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def index(tmp_path_factory):
    """Indexes the sample PDFs in a temporary folder with the real model."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("CHROMA_PATH", str(tmp_path_factory.mktemp("chroma")))
        vector_db.get_client.cache_clear()
        ingest()
        yield
    vector_db.get_client.cache_clear()


def ask(message):
    return client.post("/chat", json={"message": message})


def test_health():
    assert client.get("/healthz").json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("question", "section", "expected"),
    [
        ("How much is tuition for Explorers?", "TUITION AND FEES", "$580"),
        ("When can new families enroll?", "ENROLLMENT DATES", "March 16"),
        ("How much is after school care?", "EXTENDED CARE PROGRAM", "$240"),
        ("Who can pick up my child?", "PICK-UP POLICY", "authorized list"),
        ("What if my child has a fever?", "HEALTH AND SICK DAYS", "24 hours"),
    ],
)
def test_answers_with_the_right_passage(question, section, expected):
    body = ask(question).json()
    assert body["source"]["section"] == section
    assert expected in body["response"]


def test_says_when_the_answer_is_not_in_the_documents():
    assert ask("What is the capital of France?").json() == {
        "response": NOT_FOUND,
        "source": None,
    }


@pytest.mark.parametrize("message", ["", "a" * 501])
def test_rejects_invalid_messages(message):
    assert ask(message).status_code == 422


def test_returns_503_when_search_fails(monkeypatch):
    def fail(_):
        raise RuntimeError("index unavailable")

    monkeypatch.setattr(main, "get_answer", fail)
    assert ask("Hello").status_code == 503


def test_ingesting_twice_does_not_duplicate_passages():
    assert ingest() == ingest() == vector_db.get_collection().count()


def test_long_sections_are_split_between_sentences():
    chunks = split_text("LONG SECTION\n" + "This is one sentence. " * 50, max_length=200)
    assert len(chunks) > 1
    assert all(len(c.text) <= 200 and c.text.endswith(".") for c in chunks)
    assert {c.section for c in chunks} == {"LONG SECTION"}
