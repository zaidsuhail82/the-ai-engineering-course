"""The Extractor: messy customer emails in, clean data out."""
import json

FIELDS = ["customer", "order_number", "item", "quantity", "unit_price"]


def build_prompt(email):
    return (
        "Read this customer email and pull out the details:\n"
        f"{', '.join(FIELDS)}.\n"
        "Reply in JSON.\n\n"
        f"Email:\n{email}"
    )


def clean(answer):
    return answer.strip().removeprefix("```json").removesuffix("```")


def extract(email, model):
    answer = model(build_prompt(email))
    return json.loads(clean(answer))
