"""A tiny language model: it learns which token tends to come next, then writes one token at a time."""
import re


def tokenize(text):
    return re.findall(r"[a-z']+|[.,!?]", text.lower())
