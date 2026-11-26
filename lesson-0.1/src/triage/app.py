"""Sort one customer email into a category: the six parts of every AI app."""

CATEGORIES = ["billing", "technical", "account"]
FALLBACK = "human_review"


def build_context(email):
    return (
        "Sort this customer email into one category.\n"
        f"Reply with one word: {', '.join(CATEGORIES)}.\n\n"
        f"Email:\n{email}"
    )


def call_model(model, context):
    return model(context)
