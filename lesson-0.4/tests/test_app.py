import json

from triage.app import FALLBACK, clean, run


def model_that_says(text):
    return lambda context: text


def test_clean_removes_spaces_capitals_and_full_stops():
    assert clean(" Billing.\n") == "billing"


def test_good_answer_goes_through(tmp_path):
    log_file = tmp_path / "log.jsonl"
    answer = run("I was charged twice", model_that_says("billing"), log_file)
    assert answer == "billing"


def test_messy_answer_is_cleaned(tmp_path):
    log_file = tmp_path / "log.jsonl"
    answer = run("I was charged twice", model_that_says("Billing."), log_file)
    assert answer == "billing"


def test_unknown_answer_goes_to_a_human(tmp_path):
    log_file = tmp_path / "log.jsonl"
    answer = run("Hello?", model_that_says("I'm not sure."), log_file)
    assert answer == FALLBACK


def test_every_request_is_logged(tmp_path):
    log_file = tmp_path / "log.jsonl"
    run("My app crashes", model_that_says("technical"), log_file)
    record = json.loads(log_file.read_text())
    assert record["answer"] == "technical"


def test_cancellation_is_sorted(tmp_path):
    log_file = tmp_path / "log.jsonl"
    answer = run("Please cancel my plan", model_that_says("Cancellation!"), log_file)
    assert answer == "cancellation"


def model_that_fails(context):
    raise ConnectionError("no internet")


def test_model_failure_goes_to_a_human(tmp_path):
    log_file = tmp_path / "log.jsonl"
    answer = run("I was charged twice", model_that_fails, log_file)
    assert answer == FALLBACK
    record = json.loads(log_file.read_text())
    assert "no internet" in record["error"]


def test_model_name_is_logged(tmp_path):
    log_file = tmp_path / "log.jsonl"
    run("My app crashes", model_that_says("technical"), log_file, model_name="test-model")
    record = json.loads(log_file.read_text())
    assert record["model"] == "test-model"
