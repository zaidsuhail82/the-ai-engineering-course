"""Sort one customer email into a category: the six parts of every AI app."""
import json
import time
from datetime import datetime, timezone
from pathlib import Path

CATEGORIES = ["billing", "technical", "account", "cancellation"]
FALLBACK = "human_review"
LOG_FILE = Path("logs/requests.jsonl")


def build_context(email):
    return (
        "Sort this customer email into one category.\n"
        f"Reply with one word: {', '.join(CATEGORIES)}.\n\n"
        f"Email:\n{email}"
    )


def call_model(model, context):
    return model(context)


def clean(answer):
    return answer.strip().strip(".!").lower()


def passes_checks(answer):
    return answer in CATEGORIES


def log(email, answer, seconds, log_file, error=None, model_name=None):
    log_file.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "email": email,
        "answer": answer,
        "ms": round(seconds * 1000, 3),
        "error": error,
        "model": model_name,
    }
    with log_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def run(email, model, log_file=LOG_FILE, model_name=None):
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
    log(email, answer, time.perf_counter() - start, log_file, error, model_name)
    return answer
