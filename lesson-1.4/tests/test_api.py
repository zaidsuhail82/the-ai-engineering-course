import pytest
from fastapi.testclient import TestClient

from extractor.api import create_app

ANSWER = """{"customer": "Omar Haddad", "order_number": "B-21140",
"item": "velvet cushion", "quantity": 1, "unit_price": 18.0, "wants": "refund"}"""
EMAIL = b"I bought three velvet cushions, order B-21140. One has a hole. Omar Haddad"


@pytest.fixture
def app(tmp_path):
    """The whole app, with a stand-in model and an empty database."""
    return TestClient(create_app(lambda prompt, schema: ANSWER, tmp_path))


def upload(app, name="09_omar.txt"):
    return app.post("/documents", files={"file": (name, EMAIL)})


def test_an_upload_is_accepted_and_then_read(app):
    reply = upload(app)
    assert reply.status_code == 202
    assert reply.json() == {"id": 1, "status": "reading"}

    [document] = app.get("/documents").json()
    assert document["status"] == "done"
    assert document["fields"]["order_number"] == "B-21140"


def test_you_get_the_original_back(app):
    upload(app)
    assert app.get("/documents/1/file").content == EMAIL
    assert app.get("/documents/99/file").status_code == 404


def test_other_files_are_refused(app):
    assert upload(app, name="holiday.exe").status_code == 415
    assert app.get("/documents").json() == []


def test_a_persons_answer_becomes_the_score(app):
    upload(app)
    app.put("/documents/1/answer", json={"quantity": "3"})
    score = app.get("/score").json()
    assert score["wrong"] == 1
    assert score["mistakes"][0]["field"] == "quantity"


def test_reading_again_keeps_the_answers(app):
    upload(app)
    app.put("/documents/1/answer", json={"quantity": "1"})
    app.post("/read-again")
    assert app.get("/score").json()["right"] == 1


def test_the_page_opens(app):
    assert "<title>Extractor</title>" in app.get("/").text
