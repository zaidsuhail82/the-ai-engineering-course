import json
from pathlib import Path

import pytest

from extractor.invoices import COLUMNS, read_folder, read_invoice, read_text

INVOICES = Path(__file__).parent.parent / "invoices"
SCAN = INVOICES / "03_harbour.pdf"


def scanned(price, amount, subtotal, vat, total):
    rows = [
        ("Linen cushion covers", 24, 7.35, 176.4),
        ("Wool throws, grey", 9, 31.8, 286.2),
        ("Hessian sacks", 36, 1.85, 66.6),
        ("Cotton rope, 10 m", 14, price, amount),
    ]
    names = ("item", "quantity", "unit_price", "amount")
    return json.dumps({
        "supplier": "HARBOUR TEXTILES", "invoice_number": "38061",
        "invoice_date": "03/12/2026",
        "lines": [dict(zip(names, row)) for row in rows],
        "subtotal": subtotal, "vat": vat, "total": total,
    })


RIGHT = scanned(6.45, 90.3, 619.5, 123.9, 743.4)
SUMS_FAIL = scanned(6.35, 88.9, 618.1, 123.3, 743.4)
WRONG_BUT_ADDS_UP = scanned(6.35, 88.9, 618.1, 123.62, 741.72)


def model_that_reads(invoice, total=743.4):
    def model(prompt, schema, pdf=None):
        return json.dumps({"total": total}) if schema["title"] == "Total" else invoice

    return model


def test_a_scan_has_no_text():
    assert read_text(SCAN) == ""
    assert "OC-2291" in read_text(INVOICES / "01_oak_and_co.pdf")


def test_a_good_read_goes_through():
    assert read_invoice(SCAN, model_that_reads(RIGHT)).total == 743.4


def test_sums_that_do_not_add_up_are_refused():
    with pytest.raises(ValueError, match="subtotal plus VAT"):
        read_invoice(SCAN, model_that_reads(SUMS_FAIL))


def test_a_wrong_read_that_adds_up_is_refused_too():
    with pytest.raises(ValueError, match="read 741.72, then 743.4"):
        read_invoice(SCAN, model_that_reads(WRONG_BUT_ADDS_UP))


def test_an_empty_answer_is_refused():
    empty = {**dict.fromkeys(COLUMNS), "lines": []}
    with pytest.raises(ValueError, match="amount missing"):
        read_invoice(SCAN, model_that_reads(json.dumps(empty)))


def test_a_bad_invoice_goes_to_a_person(tmp_path):
    (tmp_path / "scan.pdf").write_bytes(SCAN.read_bytes())
    csv_file = tmp_path / "invoices.csv"
    assert read_folder(tmp_path, model_that_reads(SUMS_FAIL), csv_file) == ["scan.pdf"]
    assert "HARBOUR" not in csv_file.read_text()
