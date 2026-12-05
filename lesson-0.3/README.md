# Lesson 0.3: Your First Call to an AI Model

Part of **The AI Engineering Course**, Unit 0: Before We Build.

The email app from Lessons 0.1 and 0.2, now with a real AI model: Google's `gemini-3.5-flash-lite`,
called through the Gemini API with Google's official Python library, `google-genai`.
The tests still use stand-in models, so they run with no key, no internet and no cost.

## You need

- Python 3.11 or newer (the `google-genai` library needs it). If yours is older, install a newer one
  from https://www.python.org/downloads/ and make the venv with it: `python3.13 -m venv .venv`
  (macOS or Linux) or `py -3.13 -m venv .venv` (Windows).
- A Gemini API key from Google AI Studio: https://aistudio.google.com/apikey
  The free tier is enough for this lesson. Google's terms say you must be 18 or older to use the API,
  and that on the free tier Google may use what you send to improve its products, so never send
  private or real customer data on the free tier.

## Set up

macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    export GEMINI_API_KEY="paste-your-key-here"

Windows (PowerShell):

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    $env:GEMINI_API_KEY="paste-your-key-here"

The key lives only in your terminal session. Never write it into a file in this folder, and never commit it.

If `GOOGLE_API_KEY` is also set, Google's library uses that one instead. Remove it:
`unset GOOGLE_API_KEY` (macOS or Linux) or `Remove-Item Env:GOOGLE_API_KEY` (Windows).

## Run it

    python -m triage "I was charged twice this month"

See how many tokens one email uses:

    python -m triage.usage "I was charged twice this month"

Every request is saved in `logs/requests.jsonl`. If the model call fails, the email goes to `human_review`,
and the record's `error` field says why.

## Test it

    pytest

## Files

- `src/triage/app.py`: the six parts, now safe when the model call fails
- `src/triage/gemini_model.py`: the real model
- `src/triage/usage.py`: token counts for one email
- `src/triage/__main__.py`: run it from the terminal
- `tests/test_app.py`: the tests (stand-in models only)
