# Lesson 1.2: Schemas That Catch Bad Answers

Part of **The AI Engineering Course**, Unit 1: The Extractor.

The Extractor from Lesson 1.1 gets rules. It checks every value, sends a bad answer back to the model with
the reason, and gives the email to a person when two tries aren't enough.

## You need

- Python 3.11 or newer.
- A Gemini API key, only to run the app for real (Lesson 0.3 shows how to get one). The tests need no key.

## Set it up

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

Never write the key into a file in this folder, and never commit it.

## Run it

    python -m extractor emails

It reads every `.txt` file in the folder `emails`, prints each problem it finds, writes `orders.csv`, prints
the table, and lists any file that a person has to read.

A model doesn't write the same answer every time, so your output can be a little different from the video.
The answers in the video are real: they come from `gemini-3.5-flash-lite`, recorded on 27 December 2026,
one fresh chat for each run.

## Test it

    pytest

## Follow the video step by step

| Branch | Step |
|---|---|
| [`1.2-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s01/lesson-1.2) | The 1.1 homework: `wants`, with a fixed list of values (an enum) |
| [`1.2-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s02/lesson-1.2) | One Pydantic class replaces the schema, and three new emails |
| [`1.2-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s03/lesson-1.2) | The rules: tidy names, more than zero, and what an order number looks like |
| [`1.2-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s04/lesson-1.2) | Ask again, with the reason (one row comes out wrong) |
| [`1.2-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s05/lesson-1.2) | The test for a made-up order number (1 failed, 7 passed) |
| [`1.2-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s06/lesson-1.2) | A check that is too strict (1 failed, 7 passed) |
| [`1.2-s07`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.2-s07/lesson-1.2) | Look for the five digits (8 passed) |

## Files

- `src/extractor/order.py`: what an order looks like, and the rules it has to pass
- `src/extractor/app.py`: the prompt, the second try, `extract` for one email and `extract_folder` for all of them
- `src/extractor/gemini_model.py`: the real model, called with the schema
- `src/extractor/__main__.py`: run it from the terminal
- `tests/test_app.py`: the tests (stand-in models only)
- `emails/`: eight made-up customer emails
- `CHEATSHEET.md`: the whole lesson on one page
