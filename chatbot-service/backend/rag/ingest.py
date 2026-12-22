from pathlib import Path

from .pdf_loader import load_pdf, split_text
from .vector_db import replace_documents

PDF_FOLDER = Path(__file__).resolve().parents[1] / "data" / "pdfs"


def ingest(folder=PDF_FOLDER):
    """Indexes every PDF in the folder and returns the number of passages."""
    records = [
        {"document": path.name, "section": chunk.section, "text": chunk.text}
        for path in sorted(Path(folder).glob("*.pdf"))
        for chunk in split_text(load_pdf(path))
    ]
    if not records:
        raise ValueError(f"No text found in the PDFs in {folder}")

    replace_documents(records)
    return len(records)
