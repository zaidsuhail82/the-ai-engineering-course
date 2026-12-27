"""The Extractor: messy customer emails in, clean data out."""
import csv
import json

SCHEMA = {
    "type": "object",
    "properties": {
        "customer": {"type": ["string", "null"]},
        "order_number": {"type": ["string", "null"]},
        "item": {"type": ["string", "null"]},
        "quantity": {"type": ["integer", "null"]},
        "unit_price": {"type": ["number", "null"]},
        "wants": {
            "type": ["string", "null"],
            "enum": ["refund", "replacement", "cancel", "find_order", None],
        },
    },
    "required": ["customer", "order_number", "item", "quantity", "unit_price", "wants"],
}
FIELDS = list(SCHEMA["properties"])


def build_prompt(email):
    return (
        "Read this customer email and pull out the details:\n"
        f"{', '.join(FIELDS)}.\n"
        "Reply in JSON.\n\n"
        f"Email:\n{email}"
    )


def extract(email, model):
    try:
        return json.loads(model(build_prompt(email), SCHEMA))
    except Exception as problem:
        print("Could not read this one:", repr(problem))
        return None


def extract_folder(folder, model, csv_file):
    needs_a_person = []
    with csv_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["file", *FIELDS])
        writer.writeheader()
        for path in sorted(folder.glob("*.txt")):
            order = extract(path.read_text(encoding="utf-8"), model)
            if order is None:
                needs_a_person.append(path.name)
                continue
            writer.writerow({"file": path.name, **order})
    return needs_a_person
