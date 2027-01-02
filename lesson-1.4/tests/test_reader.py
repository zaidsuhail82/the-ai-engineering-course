import json
from pathlib import Path

from extractor.reader import read_document

LESSON = Path(__file__).parent.parent
OMAR = LESSON / "emails" / "09_omar.txt"
HARBOUR = LESSON / "invoices" / "03_harbour.pdf"


def test_each_file_goes_to_the_right_reader():
    asked_for = []

    def model(prompt, schema, pdf=None):
        asked_for.append(schema["title"])
        return json.dumps(dict.fromkeys(schema["properties"]))

    read_document(OMAR, model)
    read_document(HARBOUR, model)
    assert asked_for == ["Order", "Invoice"]


def test_no_internet_means_a_person_reads_it():
    def broken_model(prompt, schema):
        raise ConnectionError("no internet")

    result = read_document(OMAR, broken_model)
    assert result["status"] == "review"
    assert result["problem"] == "could not read it: no internet"
