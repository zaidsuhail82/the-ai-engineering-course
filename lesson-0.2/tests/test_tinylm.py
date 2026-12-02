from tinylm.model import chances, generate, tokenize, train


def test_tokenize_splits_words_and_punctuation():
    assert tokenize("Paris is the capital of France.") == [
        "paris", "is", "the", "capital", "of", "france", ".",
    ]


def test_train_counts_what_comes_next():
    model = train(tokenize("the cat sat. the cat ran. the dog sat."))
    assert chances(model, ("the", "cat")) == {"sat": 1 / 2, "ran": 1 / 2}


def test_same_seed_gives_the_same_text():
    model = train(tokenize("the cat sat. the cat ran. the dog sat."))
    first = generate(model, "the cat", temperature=1.0, seed=7)
    second = generate(model, "the cat", temperature=1.0, seed=7)
    assert first == second


def test_unknown_token_stops_the_text():
    model = train(tokenize("the cat sat."))
    assert generate(model, "madrid") == "madrid"


def test_temperature_zero_always_picks_the_most_likely_token():
    model = train(tokenize("the cat sat. the cat ran. the dog sat."))
    for seed in range(5):
        assert generate(model, "the cat", temperature=0, seed=seed) == "the cat sat."
