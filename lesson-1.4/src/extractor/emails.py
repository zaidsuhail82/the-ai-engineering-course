"""Customer emails: messy text in, clean fields out."""
from extractor.checks import check
from extractor.order import Order

MAX_TRIES = 2


def build_prompt(email):
    return (
        "Read this customer email and pull out the details:\n"
        f"{', '.join(Order.model_fields)}.\n"
        "Reply in JSON.\n\n"
        f"Email:\n{email}"
    )


def fix_prompt(email, answer, problem):
    return (
        f"{build_prompt(email)}\n"
        f"Your last answer was:\n{answer}\n\n"
        f"It has a problem:\n{problem}\n"
        "Fix it and reply in JSON."
    )


def read_email(path, model):
    email = path.read_text(encoding="utf-8")
    prompt = build_prompt(email)
    for _ in range(MAX_TRIES):
        answer = model(prompt, Order.model_json_schema())
        fields, problem = check(Order, answer, {"email": email})
        if not problem:
            break
        prompt = fix_prompt(email, answer, problem)
    return fields, problem
