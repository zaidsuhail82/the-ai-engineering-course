"""The Extractor: messy customer emails in, clean data out."""
import csv

from pydantic import ValidationError

from extractor.order import Order

FIELDS = list(Order.model_fields)
MAX_TRIES = 2


def build_prompt(email):
    return (
        "Read this customer email and pull out the details:\n"
        f"{', '.join(FIELDS)}.\n"
        "Reply in JSON.\n\n"
        f"Email:\n{email}"
    )


def what_went_wrong(error):
    lines = []
    for e in error.errors():
        field = e["loc"][0] if e["loc"] else "answer"
        lines.append(f"{field}: {e['msg'].removeprefix('Value error, ')}")
    return "\n".join(lines)


def fix_prompt(email, answer, problem):
    return (
        f"{build_prompt(email)}\n"
        f"Your last answer was:\n{answer}\n\n"
        f"It has a problem:\n{problem}\n"
        "Fix it and reply in JSON."
    )


def extract(email, model):
    prompt = build_prompt(email)
    for _ in range(MAX_TRIES):
        try:
            answer = model(prompt, Order.model_json_schema())
            return Order.model_validate_json(answer, context={"email": email})
        except ValidationError as error:
            problem = what_went_wrong(error)
            print("  Problem:", problem)
            prompt = fix_prompt(email, answer, problem)
        except Exception as problem:
            print("  Could not read this one:", repr(problem))
            return None
    return None


def extract_folder(folder, model, csv_file):
    needs_a_person = []
    with csv_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", *FIELDS])
        writer.writeheader()
        for path in sorted(folder.glob("*.txt")):
            print("Reading", path.name)
            order = extract(path.read_text(encoding="utf-8"), model)
            if order is None:
                needs_a_person.append(path.name)
                continue
            writer.writerow({"file": path.name, **order.model_dump()})
    return needs_a_person
