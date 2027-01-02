"""How good is the app? We compare what it read with what a person says is right."""


def same(a, b):
    try:
        return float(a) == float(b)
    except (TypeError, ValueError):
        return str(a or "").strip().lower() == str(b or "").strip().lower()


def flat(fields):
    """The lines of an invoice become "line 1 item", "line 1 quantity", and so on."""
    simple = {}
    for name, value in fields.items():
        if isinstance(value, list):
            for number, line in enumerate(value, start=1):
                simple |= {f"line {number} {column}": v for column, v in line.items()}
        else:
            simple[name] = value
    return simple


def mistakes_in(document):
    app, person = flat(document["fields"]), flat(document["answer"])
    return [
        {"name": document["name"], "field": field, "app": app.get(field), "person": right}
        for field, right in person.items()
        if not same(app.get(field), right)
    ]


def score(documents):
    result = {"checked": 0, "right": 0, "to_a_person": 0, "wrong": 0, "mistakes": []}
    for document in documents:
        if document["answer"] is None or document["status"] == "reading":
            continue
        mistakes = mistakes_in(document)
        result["checked"] += 1
        if document["status"] == "review":
            result["to_a_person"] += 1
        elif mistakes:
            result["wrong"] += 1
            result["mistakes"] += mistakes
        else:
            result["right"] += 1
    return result
