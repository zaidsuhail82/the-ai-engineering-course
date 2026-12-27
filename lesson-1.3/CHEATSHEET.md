# Cheat sheet: Lesson 1.3, Reading PDFs and Scans

## Two kinds of PDF

| The PDF | What `extract_text()` gives you | Send the model |
|---|---|---|
| Made by a program | The text, but the table can come out in a strange order | The text |
| A scan | Nothing. It's a photo of a page | The PDF itself |

    pages = PdfReader(path).pages
    text = "\n".join(page.extract_text() for page in pages).strip()

## Send the page

    parts = [{"type": "text", "text": prompt}]
    parts.append({
        "type": "document",
        "mime_type": "application/pdf",
        "data": base64.b64encode(pdf).decode(),
    })

Base64 turns the file into plain letters, so it can travel inside the request.

## Two checks

1. **The sums.** Quantity times price is the amount. The lines add up to the subtotal. Subtotal plus VAT is the
   total. In Pydantic, a rule about the whole object is a `@model_validator(mode="after")`.
2. **A second look.** Ask again, but only for the total. If the two totals are different, a person looks.

## What happened to one rough scan, ten times

| Result | How many | Who catches it |
|---|---|---|
| Everything right | 2 | |
| The sums don't add up | 5 | Check 1 |
| Every sum agrees, and it's wrong | 3 | Check 2 |

The model read 6.45 as 6.35, and then wrote an amount, a subtotal, a VAT and a total that fit 6.35. A model writes
one piece at a time, and each piece depends on the ones before it.

## Don't ask for better sums

I sent one bad answer back six times and said the sums don't add up. The 6.35 was never fixed. Once, the VAT became
125.30, a number that isn't on the page, and then every check passed.

- The format is wrong (a missing dash): ask again.
- A fact is wrong: give it to a person.

## Homework

One of the ten answers had the year 2024. The page says 2026. Write one rule that catches a wrong year. My answer is at
the start of Lesson 1.4.

## The business side

- A client doesn't pay for an app that is never wrong. They pay for one that says which page it isn't sure about.
- The typing goes to the software. The hard pages stay with a person: a bad scan, a strange total, a call to the
  supplier.
- Ask your client to scan at 300 dots per inch. No prompt can bring back dots that aren't in the file.

## Get experience before you get the job

1. Find one small business near you and ask for 50 old invoices. Ask for permission to use them, too.
2. Run your app on them.
3. Count three things: how many it read right, how many it sent to a person, and how many wrong ones got through.
4. Put those three numbers on one page, with the link to your code. You had a real problem and a result you can prove.

## Your CV

- Skills: "Reading PDFs and scans with an LLM, with cross-checks and human review".
- Your story, for an interview or a first client: a model misread one digit and made the sums agree with it, and a
  second look caught it.

## Sources (checked 27 December 2026)

- E-invoices for VAT in the UK from 1 April 2029:
  https://www.gov.uk/government/publications/e-invoicing-implementation-roadmap
- Documents in the Gemini API: https://ai.google.dev/gemini-api/docs/document-processing
- pypdf: https://pypdf.readthedocs.io
