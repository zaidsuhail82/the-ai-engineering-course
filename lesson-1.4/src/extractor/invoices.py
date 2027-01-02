"""Supplier invoices: PDFs and scans in, clean fields out."""
from datetime import date

from pypdf import PdfReader

from extractor.checks import check
from extractor.invoice import Invoice, Total


def read_text(path):
    pages = PdfReader(path).pages
    return "\n".join(page.extract_text() for page in pages).strip()


def build_prompt(wanted, text=""):
    prompt = (
        "Read this invoice and pull out the details:\n"
        f"{', '.join(wanted.model_fields)}.\n"
        "Reply in JSON."
    )
    return f"{prompt}\n\nInvoice:\n{text}" if text else prompt


def read_invoice(path, model, today=None):
    text = read_text(path)
    pdf = None if text else path.read_bytes()
    answer = model(build_prompt(Invoice, text), Invoice.model_json_schema(), pdf)
    fields, problem = check(Invoice, answer, {"today": today or date.today()})
    if problem or text:
        return fields, problem

    # A scan gets a second look: only the total, with no lines to follow.
    answer = model(build_prompt(Total), Total.model_json_schema(), pdf)
    second, _ = check(Total, answer)
    if second.get("total") != fields["total"]:
        problem = f"total: read {fields['total']}, then {second.get('total')}"
    return fields, problem
