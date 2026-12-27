# Lesson 1.3: Reading PDFs and Scans

Part of **The AI Engineering Course**, Unit 1: The Extractor.

The Extractor learns to read invoices. It takes the text out of a normal PDF, sends a scan to the model as a
page, checks the sums, looks at the total a second time, and gives the invoice to a person when something
doesn't match.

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

    python -m extractor.invoices invoices

It reads every PDF in the folder `invoices`, writes `invoices.csv`, prints the table, and lists any file that a
person has to look at. The email app from Lesson 1.2 still works: `python -m extractor emails`.

A model doesn't write the same answer every time, so your output can be different from the video.
`03_harbour.pdf` is a rough scan on purpose. The answers in the video are real: they come from
`gemini-3.5-flash-lite`, recorded on 27 December 2026, one fresh chat for each run.

## Test it

    pytest

## Follow the video step by step

| Branch | Step |
|---|---|
| [`1.3-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s01/lesson-1.3) | Take the text out of a PDF with pypdf, and count the characters (the scan has zero) |
| [`1.3-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s02/lesson-1.3) | One class for an invoice, and a small class for each line |
| [`1.3-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s03/lesson-1.3) | A scan has no text, so send the page itself |
| [`1.3-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s04/lesson-1.3) | Check the sums |
| [`1.3-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s05/lesson-1.3) | Look twice: ask only for the total, and compare |
| [`1.3-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.3-s06/lesson-1.3) | The tests (14 passed) |

The first commit also has the answer to the 1.2 homework: the error message in `order.py` describes the pattern
in words, with no example in it.

## Files

- `src/extractor/invoice.py`: what an invoice looks like, and the sums it has to pass
- `src/extractor/invoices.py`: read the text, ask the model, look twice, and read a whole folder
- `src/extractor/gemini_model.py`: the real model, which can take a PDF now
- `src/extractor/order.py`, `app.py`, `__main__.py`: the email app from Lesson 1.2
- `tests/`: the tests (stand-in models only)
- `invoices/`: three made-up invoices, and the last one is a scan
- `CHEATSHEET.md`: the whole lesson on one page
