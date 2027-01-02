import json
from datetime import date
from pathlib import Path

from extractor.invoices import read_invoice, read_text

INVOICES = Path(__file__).parent.parent / "invoices"
SCAN = INVOICES / "03_harbour.pdf"


def scanned(price, amount, subtotal, vat, total, invoice_date="03/12/2026"):
    rows = [
        ("Linen cushion covers", 24, 7.35, 176.4),
        ("Wool throws, grey", 9, 31.8, 286.2),
        ("Hessian sacks", 36, 1.85, 66.6),
        ("Cotton rope, 10 m", 14, price, amount),
    ]
    names = ("item", "quantity", "unit_price", "amount")
    return json.dumps({
        "supplier": "HARBOUR TEXTILES", "invoice_number": "38061",
        "invoice_date": invoice_date,
        "lines": [dict(zip(names, row)) for row in rows],
        "subtotal": subtotal, "vat": vat, "total": total,
    })


RIGHT = scanned(6.45, 90.3, 619.5, 123.9, 743.4)
SUMS_FAIL = scanned(6.35, 88.9, 618.1, 123.3, 743.4)
WRONG_BUT_ADDS_UP = scanned(6.35, 88.9, 618.1, 123.62, 741.72)


def problem_with(answer, today=date(2026, 12, 27)):
    """A stand-in model: it reads the page like this, and the total on its own is 743.40."""
    def model(prompt, schema, pdf=None):
        return json.dumps({"total": 743.4}) if schema["title"] == "Total" else answer

    return read_invoice(SCAN, model, today)[1]


def test_a_scan_has_no_text():
    assert read_text(SCAN) == ""
    assert "OC-2291" in read_text(INVOICES / "01_oak_and_co.pdf")


def test_a_good_read_goes_through():
    assert problem_with(RIGHT) is None


def test_sums_that_do_not_add_up_are_a_problem():
    assert "subtotal plus VAT" in problem_with(SUMS_FAIL)


def test_a_wrong_read_that_adds_up_is_a_problem_too():
    assert problem_with(WRONG_BUT_ADDS_UP) == "total: read 741.72, then 743.4"


def test_an_empty_answer_is_a_problem():
    empty = {name: None for name in json.loads(RIGHT)} | {"lines": []}
    assert "amount missing" in problem_with(json.dumps(empty))


def test_a_wrong_year_is_a_problem():
    wrong_year = scanned(6.45, 90.3, 619.5, 123.9, 743.4, invoice_date="03/12/2024")
    assert "check the year" in problem_with(wrong_year)


def test_a_december_invoice_is_fine_in_january():
    assert problem_with(RIGHT, today=date(2027, 1, 2)) is None
