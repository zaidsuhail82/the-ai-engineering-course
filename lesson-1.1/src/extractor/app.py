"""The Extractor: messy customer emails in, clean data out."""
import json

SCHEMA = {
    "type": "object",
    "properties": {
        "customer": {"type": ["string", "null"]},
        "order_number": {"type": ["string", "null"]},
        "item": {"type": ["string", "null"]},
        "quantity": {"type": ["integer", "null"]},
        "unit_price": {"type": ["number", "null"]},
    },
    "required": ["customer", "order_number", "item", "quantity", "unit_price"],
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
    answer = model(build_prompt(email), SCHEMA)
    return json.loads(answer)
