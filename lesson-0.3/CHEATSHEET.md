# Lesson 0.3 cheat sheet: Your First Call to an AI Model

**The AI Engineering Course, Unit 0: Before We Build**

The stand-in model is gone. The app now calls a real model, Google's Gemini 3.5 Flash-Lite, over the internet. And it is safer than before: if the call fails, the email goes to a person and the log says why.

## The words

- **API (application programming interface):** a set of rules that lets one program ask another program to do something. A web API does it over the internet.
- **Request and response:** what your app sends, and what comes back. Both are JSON.
- **Endpoint:** the address a request goes to.
- **API key:** a long secret code sent with every request. It says who is asking, whose limits apply, and who pays.
- **Environment variable:** a named value your terminal hands to every program it starts. The key lives there, never in your code.
- **SDK (software development kit):** a provider's own library. It builds the request, sends it, and turns the response into Python objects.
- **Client:** the object that talks to the API.
- **Timeout:** how long you are willing to wait for an answer.
- **Tuple:** like a list that can't be changed, so it can be a dictionary key (the 0.2 homework).
- **`raise`:** stop here, and report this error. **`try` / `except`:** run these lines, and if an error happens, run these other lines instead of crashing.

## Get a key, keep it secret

1. Go to Google AI Studio, sign in, click **Get API key**, and create one. The free tier has daily limits, which is plenty for this course.
2. Google's terms: you must be 18 or older. On the free tier, Google may use what you send to improve its products, and people may read it. Never send private information or real customer emails on the free tier.
3. Never put the key in your code. Set it in your terminal. The name must be exactly `GEMINI_API_KEY`:

```bash
export GEMINI_API_KEY="your key"          # macOS or Linux
$env:GEMINI_API_KEY = "your key"          # Windows PowerShell
```

It lasts until you close the terminal. If `GOOGLE_API_KEY` is also set, Google's library uses that one instead, so remove it: `unset GOOGLE_API_KEY` (macOS or Linux) or `Remove-Item Env:GOOGLE_API_KEY` (Windows).

## The real model, in one file

```python
"""A real AI model: Google's Gemini, called through the Gemini API."""
from google import genai

MODEL = "gemini-3.5-flash-lite"


def gemini_model(context):
    client = genai.Client()
    interaction = client.interactions.create(model=MODEL, input=context, timeout=30)
    return interaction.output_text or ""
```

- `genai.Client()` with nothing in the brackets finds the key in `GEMINI_API_KEY` by itself.
- No temperature: Google's newest models ignore it, and this model is one of them.
- `or ""` always hands back a string. An empty answer simply fails the check.
- The exact model name sits in one constant. Providers retire models; you change one line, on purpose, with your tests running.

## Commands

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.3

python3 -m venv .venv            # Python 3.11 or newer. Windows: py -m venv .venv
                                 # older Python? install a newer one from python.org, then: python3.13 -m venv .venv (Windows: py -3.13 -m venv .venv)
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt  # google-genai 3.6.1 and the packages it needs, all pinned

pytest                                               # 7 passed, no key and no internet needed
python -m triage "I was charged twice this month"   # Send to: billing
python -m triage.usage "I was charged twice this month"   # the answer and the token counts

git checkout 0.3-s04             # jump to step 4 of the video
git checkout main                # back to the finished code
```

## What it costs

Gemini 3.5 Flash-Lite on the paid tier: $0.30 per million input tokens, $2.50 per million output tokens (output includes any thinking tokens). Source: Google AI Studio pricing page. One short email ("I was charged twice this month") used 33 input tokens and 1 output token, so it costs about $0.0000124, a little over a thousandth of a cent. A million emails like it: about $12.40. A longer, real customer email used 93 input tokens, nearly three times as many. Most of the cost is the input: the instruction and the email. Context engineering is about cost as well as good answers.

## The mistake, and the fix

A call over the internet can fail: no connection, a wrong or expired key, too many requests, or a problem on Google's side. Before the fix, a failed call crashed the app. It never reached the fallback and never wrote to the log.

- **Catch it:** a stand-in that raises `ConnectionError("no internet")`, and a test that expects the fallback and the error in the log. It fails first (step `0.3-s05`).
- **Fix it:** treat a failed call like a bad answer (step `0.3-s06`):

```python
def run(email, model, log_file=LOG_FILE):
    start = time.perf_counter()
    context = build_context(email)
    error = None
    try:
        answer = clean(call_model(model, context))
    except Exception as problem:
        answer = ""
        error = repr(problem)
    if not passes_checks(answer):
        answer = FALLBACK
    log(email, answer, time.perf_counter() - start, log_file, error)
    return answer
```

Catching every error is a choice with a cost: it also catches your own bugs. That's why every error is logged, and why you read your logs.

## Why the tests never call the real API

A test that calls a real API is slow, costs money, needs a key, fails when the internet does, and can pass today and fail tomorrow with no change to your code. Tests prove your code. The real model is checked by evaluation, in Unit 2.

## Homework

Add the model's name to every log record, so you can compare models later. Then write a test that proves it. The answer is at the start of Lesson 0.4.

## Your CV line

If you built it yourself, add under **skills**: *LLM API integration with the Google Gemini API, API keys kept in environment variables, and error handling with fallbacks.* In an interview, explain why your tests don't call the real API.

## Next lesson

Unit 0, Lesson 0.4: Git, GitHub and Tests on Every Push.
