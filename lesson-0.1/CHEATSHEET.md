# Lesson 0.1 cheat sheet: What AI Engineers Actually Do

**The AI Engineering Course, Unit 0: Before We Build**

Most AI engineers don't make the models. They take a model that already exists and build a real product around it.

## Five jobs, side by side

| Job | What they do | Example |
|---|---|---|
| Research scientist | Invents new kinds of models and new ways to train them | A way for a model to learn from fewer examples |
| Machine learning engineer | Trains models on a company's own data and keeps them running | A model that spots fraud in card payments |
| Data scientist | Uses data to answer business questions | Why did sales drop last month? |
| Software engineer | Builds the product: the screens, where the data is stored, and the code that joins them | The app itself |
| **AI engineer** | **Takes a model that already exists and builds a real product around it** | **The email sorter in this lesson** |

## The six parts of every AI app

| Part | In a restaurant | In our app | In the code |
|---|---|---|---|
| 1. Input | A customer gives an order | The email | `run(email, model)` |
| 2. Context | The ticket the waiter writes for the kitchen | Instructions, the allowed answers and the email | `build_context(email)` |
| 3. Model | The chef | A stand-in model (a real one in Lesson 0.3) | `call_model(model, context)` |
| 4. Check | The head chef checks every plate | Is the answer one we allow? If not, use the fallback | `clean(answer)`, `passes_checks(answer)`, `FALLBACK` |
| 5. Action | The waiter serves the plate | The email goes to the right team | `print("Send to:", ...)` |
| 6. Measure | The manager's notebook | A log of every request | `log(...)` writes `logs/requests.jsonl` |

The model is one of the six parts. The other five are your job.

## Commands

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.1

python3 -m venv .venv            # Windows: py -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m triage "I was charged twice"   # Send to: billing
pytest                                   # 5 passed

git checkout 0.1-s04             # jump to step 4 of the video
git checkout main                # back to the finished code
```

## The mistake, and the fix

The stand-in model answers `Billing.` with a capital and a full stop, the way real models often do. `'Billing.' in CATEGORIES` is `False`, so a good answer went to the fallback.

- **Find it:** `repr(answer)` shows the hidden characters: `'Billing.'`
- **Catch it:** a test with a messy answer fails first (step `0.1-s06`).
- **Fix it:** clean the answer before checking it (step `0.1-s07`):

```python
def clean(answer):
    return answer.strip().strip(".").lower()
```

## Words from this lesson

- **Context:** everything you send to the model along with the input.
- **Fallback:** a safe plan B when an answer fails the check. Here, a person reads the email.
- **Log:** a written record of every request, so you can see what happened and fix problems later.
- **Virtual environment:** a private folder of packages for one project (`.venv`).
- **Pinning a version:** writing the exact version in `requirements.txt`, so everyone gets the same one.
- **JSON Lines:** one JSON record per line of a file.
- **Test:** code that checks your code. `pytest` finds and runs every function whose name starts with `test_`.

## Homework

Add a fourth category called cancellation. Make the stand-in model answer `"Cancellation!"` for cancellation emails. Make your app handle it, write a test that proves it, and run `pytest` until it passes. The answer is at the start of Lesson 0.2.

## Your CV line

Put **AI Engineer** as your target job title. Under skills, add **Python testing with pytest**. Only add it if you wrote and ran the tests yourself.

## Next lesson

Unit 0, Lesson 0.2: How an AI Model Works, Without the Math.
