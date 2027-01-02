# Lesson 1.4: Make It Yours: Your Documents, Your Score

Part of **The AI Engineering Course**, Unit 1: The Extractor.

The Extractor becomes an app. You add emails, PDFs and scans in the browser, an AI model reads them, a person checks
the ones it isn't sure about, and the app keeps a score of how often it was right.

![The app: a scanned invoice on the left, and the fields a person can correct on the right](screen.jpg)

## You need

- Python 3.12 or newer.
- A Gemini API key, only to read documents for real (Lesson 0.3 shows how to get one). The tests need no key.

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

    python -m extractor

Open http://127.0.0.1:8000 and add the files from the folders `emails` and `invoices`, or your own. At
http://127.0.0.1:8000/docs you can see every request the API accepts, and try it.

Everything is saved in the folder `data`: the database, and a copy of every document. Delete that folder to start
again. The app only answers your own computer, and it has no login, so don't put it on the internet like this. That's
the next lesson.

## The four parts

| Part | Where | What it does |
|---|---|---|
| Front end | `src/extractor/web/` | The screen: the list, the document, the fields and the score |
| API | `src/extractor/api.py` | Takes requests from the screen, and reads documents in the background |
| Database | `src/extractor/database.py` | Remembers every document, what the AI read, and what a person says is right |
| Reader | `src/extractor/reader.py` | One door for emails, PDFs and scans. Only this part talks to the AI |

## Test it

    pytest

27 tests. They use stand-in models, so they need no key and no internet.

## The bug in the video

I added 15 files at once, and Daniel's file showed Priya's name. Every upload shared one SQLite connection, and a
connection only remembers the last row it added. Two uploads got the same number, and one file landed on top of the
other.

| 15 files at once, 20 runs each | Runs with a mix-up |
|---|---|
| One shared connection | 20 of 20 |
| A connection for every call, and `RETURNING id` | 0 of 20 |

`tests/test_database.py` adds 200 files, eight at a time, and checks that every file gets its own number. It fails on
the old code and passes on the new code.

## The score

| 15 documents, checked by a person | |
|---|---|
| Right | 12 |
| Sent to a person | 1 |
| Wrong, and nobody was told | 2 |

The model's answers are real: `gemini-3.5-flash-lite`, recorded on 27 December 2026 and played back for the video. Two
of them, the second tries for `06_grace.txt` and `07_ben.txt`, were recorded with Lesson 1.2's wording of the error
message. A model doesn't write the same answer every time, so your score can be different.

## Pack it into one file

    pip wheel . --no-deps -w dist
    pip install dist/extractor-1.4.0-py3-none-any.whl
    extractor

## Follow the video step by step

| Branch | Step | Tests |
|---|---|---|
| [`1.4-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s01/lesson-1.4) | The homework from 1.3: a rule for the year | 16 pass |
| [`1.4-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s02/lesson-1.4) | Step 1, the reader: one door for every document | 14 pass |
| [`1.4-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s03/lesson-1.4) | Step 2, the database | 16 pass |
| [`1.4-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s04/lesson-1.4) | Step 3, the API | 19 pass |
| [`1.4-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s05/lesson-1.4) | Step 4, the screen. The bug is in here | 20 pass |
| [`1.4-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s06/lesson-1.4) | Step 5, a test that shows the bug | 1 fails, on purpose |
| [`1.4-s07`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s07/lesson-1.4) | Step 5, the fix | 21 pass |
| [`1.4-s08`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s08/lesson-1.4) | Step 6, the score | 27 pass |
| [`1.4-s09`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.4-s09/lesson-1.4) | Step 7, pack it | 27 pass |

Step 1 has fewer tests than the homework, because the old commands that read a whole folder are gone.

## Files

- `src/extractor/emails.py`, `order.py`: read an email, and the rules for an order
- `src/extractor/invoices.py`, `invoice.py`: read an invoice, and the rules for its sums and its year
- `src/extractor/checks.py`: does the answer pass the rules? Used for both
- `src/extractor/gemini_model.py`: the real model
- `src/extractor/score.py`: compares what the AI read with what a person says
- `src/extractor/__main__.py`: starts the app
- `emails/`, `invoices/`: twelve made-up emails and three made-up invoices
- `CHEATSHEET.md`: the whole lesson on one page
