# Cheat sheet: Lesson 1.4, Make It Yours

## An app has four parts

| The plain word | The work word | Here |
|---|---|---|
| The screen | Front end | `web/`: HTML (what's on the page), CSS (how it looks), JavaScript (what happens when you click) |
| The way in | API | `api.py`, with FastAPI |
| The memory | Database | `database.py`, with SQLite |
| The part that talks to the AI | Model layer | `reader.py` and the files behind it |

Files become one app because they import each other. Python opens the first one, `__main__.py`, and that one asks for
the next.

## The requests

| Request | It means |
|---|---|
| `POST /documents` | Here's a new file. The answer is 202: accepted, not finished yet |
| `GET /documents` | Show me the list |
| `GET /documents/9/file` | Show me the original |
| `PUT /documents/9/answer` | This is what's right |
| `GET /score` | How good is the app? |
| `POST /read-again` | Read every document again |

Slow work goes to the background, so the screen never freezes.

## Three habits for data that comes from outside

1. Put a `?` in the SQL and send the value separately. Then a name can only be a name.
2. Save a file under your own number, never under the name that came with it.
3. Check the type of the file before you do anything else.

## The bug: a race condition

Two things run at the same time, and the result depends on who gets there first.

1. Write a test that shows it: 200 files, eight at a time, every file has to get its own number.
2. See it fail.
3. Fix it. Here: every call opens its own connection, and the insert gives the number back (`RETURNING id`).
4. See it pass.

If a warning stops you, find out what it protects before you switch it off.

## Three numbers, not one

| | What it costs |
|---|---|
| Right | Nothing |
| Sent to a person | A few minutes |
| Wrong, and nobody was told | Much more. This is the number to watch |

Two apps can have the same accuracy and very different costs. Work it out with your own prices.

**How many documents are enough?** If you tested `n` documents and found no mistakes, the real error rate can still be
as high as `3 / n`. With 30 that's 10%, with 300 it's 1%.

At work, the check is called an *evaluation* (or *eval*), and the answers from a person are the *golden dataset*.

## The same app at a big company

| Ours | At work | Why |
|---|---|---|
| SQLite | PostgreSQL | Thousands of people write at the same time |
| A background task | A queue | A job isn't lost when a machine stops |
| A folder | Cloud storage | The files outlive the computer |
| An open door | A login | Everybody signs in first |

## Homework

1. Decide what `quantity` means: how many they bought, or how many the message is about. Write it in one sentence in
   `order.py`. Press **Read everything again**, and keep the change only if the score goes up.
2. Add your own documents until you have 50, and check them by hand. Ask for permission, take out the real names, and
   never put a customer's documents on GitHub.

## Your CV

- When the homework is done: "Built a document processing app with FastAPI, SQLite and an LLM, with human review and a
  50-document evaluation set."
- Your story, for an interview: what you saw (Daniel's file, Priya's name), the test that caught it, and how you fixed
  it.

## Sources (checked 2 January 2027)

- A connection remembers its last insert: https://sqlite.org/c3ref/last_insert_rowid.html
- SQLite is on every iPhone and every Android device: https://sqlite.org/mostdeployed.html
- FastAPI: https://fastapi.tiangolo.com
- 72 hours to report a data breach in the UK, when people are at risk: https://ico.org.uk/pdb
- The rule of three: Hanley and Lippman-Hand, "If nothing goes wrong, is everything all right?", JAMA, 1983
