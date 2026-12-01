from dataclasses import dataclass
from pathlib import Path
import re

@dataclass(frozen=True)
class Chunk:
    page: int
    text: str

def load(path):
    path = Path(path)
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        pages = [(i, p.extract_text() or "") for i, p in enumerate(PdfReader(path).pages, 1)]
    else:
        parts = re.split(r"(?m)^=== PAGE (\d+) ===[ \t]*\n", path.read_text(encoding="utf-8"))
        if parts[0].strip() or len(parts) < 3:
            raise ValueError("Expected page-marked text")
        pages = [(int(parts[i]), parts[i+1]) for i in range(1, len(parts), 2)]
    return [Chunk(page, line.strip()) for page, body in pages for line in body.splitlines() if line.strip()]
