# Lesson 1.1: Messy Text to Clean Data

Part of **The AI Engineering Course**, Unit 1: The Extractor.

The core of a new app. It reads a customer's email and pulls out five things: the name, the order number,
the item, how many, and the price. It does that for a whole folder, and writes one clean table.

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

It reads every `.txt` file in the folder `emails`, writes `orders.csv`, prints the table, and lists any
file that a person has to read. In steps 1 to 4 you run it on one email instead:

    python -m extractor emails/01_priya.txt

A model doesn't write the same answer every time, so your output can be a little different from the video.
The answers in the video are real: they come from `gemini-3.5-flash-lite`, recorded on 26 December 2026,
one fresh chat for each run.

## Test it

    pytest

## Follow the video step by step

| Branch | Step |
|---|---|
| [`1.1-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s01/lesson-1.1) | Just ask for JSON (it crashes on the code fence) |
| [`1.1-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s02/lesson-1.1) | Cut the fence off, and print the total (the same price can print twice) |
| [`1.1-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s03/lesson-1.1) | Send a JSON Schema with the request |
| [`1.1-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s04/lesson-1.1) | Every field can be null, and the app lists what's missing |
| [`1.1-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s05/lesson-1.1) | The whole folder into one CSV |
| [`1.1-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s06/lesson-1.1) | The tests (2 failed, 3 passed) |
| [`1.1-s07`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s07/lesson-1.1) | A bad answer goes to a person, and the rest go on (5 passed) |

## Files

- `src/extractor/app.py`: the schema, the prompt, `extract` for one email and `extract_folder` for all of them
- `src/extractor/gemini_model.py`: the real model, called with the schema
- `src/extractor/__main__.py`: run it from the terminal
- `tests/test_app.py`: the tests (stand-in models only)
- `emails/`: five made-up customer emails
- `CHEATSHEET.md`: the whole lesson on one page
