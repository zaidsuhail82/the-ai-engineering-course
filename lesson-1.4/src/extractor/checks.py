"""Does the AI's answer pass our rules? Used for every kind of document."""
import json

from pydantic import ValidationError


def what_went_wrong(error):
    lines = []
    for e in error.errors():
        field = e["loc"][0] if e["loc"] else "answer"
        lines.append(f"{field}: {e['msg'].removeprefix('Value error, ')}")
    return "\n".join(lines)


def check(wanted, answer, context=None):
    """Two things come back: the fields, and the problem (None if there isn't one)."""
    try:
        return wanted.model_validate_json(answer, context=context).model_dump(), None
    except ValidationError as error:
        problem = what_went_wrong(error)
    try:
        return json.loads(answer), problem
    except ValueError:
        return {}, problem
