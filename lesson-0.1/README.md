# Lesson 0.1: What AI Engineers Actually Do

Part of **The AI Engineering Course**, Unit 0: Before We Build.

A small app that sorts a customer email into one category, built from the six parts every AI app has:
input, context, model, check, action and measure. It uses a stand-in model, so it runs with no API key.
In Lesson 0.3 the stand-in is swapped for a real model.

## Set up (Python 3.10 or newer)

macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Windows (PowerShell):

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

## Run it

    python -m triage "I was charged twice this month"

Every request is saved in `logs/requests.jsonl`, one JSON record per line.

## Test it

    pytest

## Files

- `src/triage/app.py`: the six parts
- `src/triage/fake_model.py`: the stand-in model
- `src/triage/__main__.py`: run it from the terminal
- `tests/test_app.py`: the tests
