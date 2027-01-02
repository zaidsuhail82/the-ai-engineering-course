"""Supplier invoices: PDFs and scans in, clean rows out."""
import csv
import sys
from datetime import date
from pathlib import Path

from pydantic import ValidationError
from pypdf import PdfReader

from extractor.app import what_went_wrong
from extractor.gemini_model import gemini_model
from extractor.invoice import Invoice, Total

COLUMNS = ["supplier", "invoice_number", "invoice_date", "subtotal", "vat", "total"]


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


def ask(wanted, model, text="", pdf=None, today=None):
    answer = model(build_prompt(wanted, text), wanted.model_json_schema(), pdf)
    context = {"today": today or date.today()}
    return wanted.model_validate_json(answer, context=context)


def read_invoice(path, model, today=None):
    text = read_text(path)
    if text:
        return ask(Invoice, model, text=text, today=today)

    pdf = path.read_bytes()
    invoice = ask(Invoice, model, pdf=pdf, today=today)
    second = ask(Total, model, pdf=pdf)
    if second.total != invoice.total:
        raise ValueError(f"total: read {invoice.total}, then {second.total}")
    return invoice


def reason(error):
    if isinstance(error, ValidationError):
        return what_went_wrong(error)
    return error


def read_folder(folder, model, csv_file):
    needs_a_person = []
    with csv_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", *COLUMNS])
        writer.writeheader()
        for path in sorted(folder.glob("*.pdf")):
            print("Reading", path.name)
            try:
                invoice = read_invoice(path, model)
            except Exception as error:
                print("  A person should look:", reason(error))
                needs_a_person.append(path.name)
                continue
            writer.writerow({"file": path.name, **invoice.model_dump(include=set(COLUMNS))})
    return needs_a_person


if __name__ == "__main__":
    csv_file = Path("invoices.csv")
    needs_a_person = read_folder(Path(sys.argv[1]), gemini_model, csv_file)
    print(csv_file.read_text(encoding="utf-8"))
    print("Needs a person:", needs_a_person or "none")
