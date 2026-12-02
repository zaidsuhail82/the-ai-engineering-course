"""A tiny language model: it learns which token tends to come next, then writes one token at a time."""
import random
import re
from collections import Counter, defaultdict
from pathlib import Path


def tokenize(text):
    return re.findall(r"[a-z']+|[.,!?]", text.lower())


def train(tokens):
    model = defaultdict(Counter)
    for first, second, following in zip(tokens, tokens[1:], tokens[2:]):
        model[(first, second)][following] += 1
    return model


def load(path="data/corpus.txt"):
    return train(tokenize(Path(path).read_text(encoding="utf-8")))


def chances(model, token):
    counts = model.get(token, {})
    total = sum(counts.values())
    return {word: count / total for word, count in counts.items()}


def adjust(options, temperature):
    if temperature == 0:
        top = max(options, key=options.get)
        return {top: 1.0}
    weights = {word: chance ** (1 / temperature) for word, chance in options.items()}
    total = sum(weights.values())
    return {word: weight / total for word, weight in weights.items()}


def pick(options, temperature, rng):
    adjusted = adjust(options, temperature)
    return rng.choices(list(adjusted), list(adjusted.values()))[0]


def generate(model, prompt, temperature=1.0, seed=0, max_tokens=20):
    rng = random.Random(seed)
    tokens = tokenize(prompt)
    for _ in range(max_tokens):
        options = chances(model, tuple(tokens[-2:]))
        if not options:
            break
        tokens.append(pick(options, temperature, rng))
        if tokens[-1] == ".":
            break
    return join(tokens)


def join(tokens):
    return " ".join(tokens).replace(" .", ".").replace(" ,", ",")
