"""A tiny language model: it learns which token tends to come next, then writes one token at a time."""
import re
from collections import Counter, defaultdict
from pathlib import Path


def tokenize(text):
    return re.findall(r"[a-z']+|[.,!?]", text.lower())


def train(tokens):
    model = defaultdict(Counter)
    for current, following in zip(tokens, tokens[1:]):
        model[current][following] += 1
    return model


def load(path="data/corpus.txt"):
    return train(tokenize(Path(path).read_text(encoding="utf-8")))


def chances(model, token):
    counts = model.get(token, {})
    total = sum(counts.values())
    return {word: count / total for word, count in counts.items()}
