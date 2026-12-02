# Lesson 0.2: How an AI Model Works, Without the Math

Part of **The AI Engineering Course**, Unit 0: Before We Build.

This folder has two things:

- `triage`: the email app from Lesson 0.1, with the homework answer (a `cancellation` category).
- `tinylm`: a tiny language model in plain Python. It splits text into tokens, learns which token tends to
  come next, and writes one token at a time, with a temperature setting. It shows, in about 50 lines,
  why real models give different answers and why they sometimes make things up.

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

How a real tokenizer splits text (downloads OpenAI's o200k_base file the first time):

    python -m tinylm.real_tokens "I was charged twice this month."

The chance of each next token, after "the" (add a temperature as the second word, for example 0.5):

    python -m tinylm.peek "the"

Let the tiny model write. The second word is the temperature, the third is the seed:

    python -m tinylm "the river in" 1.0 0
    python -m tinylm "the river in" 0
    python -m tinylm "madrid is the capital of" 0

The training text is `data/corpus.txt`. Change it, and the model changes.

## Test it

    pytest

## Files

- `src/tinylm/model.py`: tokenize, train, chances, adjust (temperature), pick, generate
- `src/tinylm/peek.py`: print the chances for the next token
- `src/tinylm/real_tokens.py`: a real tokenizer, for comparison
- `src/tinylm/__main__.py`: let the model write from the terminal
- `data/corpus.txt`: the training text
- `src/triage/`: the email app from Lesson 0.1
- `tests/`: the tests for both
