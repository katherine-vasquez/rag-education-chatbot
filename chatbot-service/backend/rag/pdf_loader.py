import re
from dataclasses import dataclass

from pypdf import PdfReader

MAX_CHUNK_LENGTH = 700
MIN_CHUNK_LENGTH = 40

# A line in capital letters, such as "TUITION AND FEES", starts a new section.
HEADING = re.compile(r"^[A-Z][A-Z0-9 &,'()/-]{3,60}$")


@dataclass
class Chunk:
    section: str
    text: str


def load_pdf(file_path):
    reader = PdfReader(file_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def split_text(text, max_length=MAX_CHUNK_LENGTH):
    """Splits a document into one chunk per section.

    Sections longer than max_length are divided between sentences.
    """
    sections = [("", [])]
    for line in text.splitlines():
        line = " ".join(line.split())
        if not line:
            continue
        if HEADING.match(line):
            sections.append((line, []))
        else:
            sections[-1][1].append(line)

    chunks = []
    for heading, lines in sections:
        current = ""
        for sentence in re.split(r"(?<=[.!?])\s+", " ".join(lines)):
            if current and len(current) + len(sentence) + 1 > max_length:
                chunks.append(Chunk(heading, current))
                current = ""
            current = f"{current} {sentence}".strip()
        # Very short text without a heading is usually a title or page number.
        if current and (heading or len(current) >= MIN_CHUNK_LENGTH):
            chunks.append(Chunk(heading, current))

    return chunks
