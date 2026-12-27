"""Supplier invoices: PDFs and scans in, clean rows out."""
import sys
from pathlib import Path

from pypdf import PdfReader


def read_text(path):
    pages = PdfReader(path).pages
    return "\n".join(page.extract_text() for page in pages).strip()


if __name__ == "__main__":
    for path in sorted(Path(sys.argv[1]).glob("*.pdf")):
        print(path.name, len(read_text(path)), "characters")
