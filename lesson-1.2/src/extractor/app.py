"""The Extractor: messy customer emails in, clean data out."""
import csv

from pydantic import ValidationError

from extractor.order import Order

FIELDS = list(Order.model_fields)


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


def extract(email, model):
    try:
        answer = model(build_prompt(email), Order.model_json_schema())
        return Order.model_validate_json(answer, context={"email": email})
    except ValidationError as error:
        print("  Problem:", what_went_wrong(error))
        return None
    except Exception as problem:
        print("  Could not read this one:", repr(problem))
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
