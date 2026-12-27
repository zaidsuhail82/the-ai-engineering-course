"""Supplier invoices: PDFs and scans in, clean rows out."""
import sys
from pathlib import Path

from pypdf import PdfReader

from extractor.gemini_model import gemini_model
from extractor.invoice import Invoice


def read_text(path):
    pages = PdfReader(path).pages
    return "\n".join(page.extract_text() for page in pages).strip()


def build_prompt(wanted, text):
    return (
        "Read this invoice and pull out the details:\n"
        f"{', '.join(wanted.model_fields)}.\n"
        "Reply in JSON.\n\n"
        f"Invoice:\n{text}"
    )


def read_invoice(path, model):
    text = read_text(path)
    answer = model(build_prompt(Invoice, text), Invoice.model_json_schema())
    return Invoice.model_validate_json(answer)


if __name__ == "__main__":
    for path in sorted(Path(sys.argv[1]).glob("*.pdf")):
        invoice = read_invoice(path, gemini_model)
        print(path.name, invoice.supplier, invoice.total, sep=" | ")
