# Lesson 0.2 cheat sheet: How an AI Model Works, Without the Math

**The AI Engineering Course, Unit 0: Before We Build**

A language model reads tokens, gives a chance to every possible next token, picks one, adds it, and repeats. Four ideas explain most of how it behaves.

## The four ideas

| Idea | What it means | Why an engineer cares |
|---|---|---|
| 1. Tokens | Text is cut into pieces before the model sees it: common words, pieces of rare words, punctuation. Each piece has an ID number. | You pay per token, and every model has a limit on tokens per request. |
| 2. Prediction | The model gives a chance to every token in its vocabulary for what comes next. It writes one token at a time: predict, pick, add, repeat. | Long answers cost more and take longer. |
| 3. Choosing | One token is picked at random, weighted by the chances. Temperature is the dial: low makes likely tokens even more likely, high spreads the chances out. | The same question can get different answers. Your code must handle that. |
| 4. Making things up | The model learns to write text that is likely. Likely is not the same as true. A confident false answer is called a hallucination. | Never trust an answer because it sounds sure: give facts in the context, check, fall back, measure. |

## Real numbers from the lesson

- `"I was charged twice this month."` is **7 tokens** in OpenAI's o200k_base tokenizer.
- `"Suhail"` is 3 tokens: `S`, `uh`, `ail`. `"unbelievably"` is 3: `un`, `bel`, `ievably`.
- o200k_base has about **200,000** token IDs.
- Llama 3.1 was trained on **more than 15 trillion** tokens. Its biggest version has **405 billion** parameters.
- Gemini 3.5 Flash-Lite takes up to about **a million** input tokens (its context window).
- Many of the newest models don't let you set temperature. Claude's newest models return an error; Google's newest Gemini models ignore it.

## The tiny model, in one file

| Function | What it does |
|---|---|
| `tokenize(text)` | Lowercase the text, then find words and punctuation marks with a regular expression. |
| `train(tokens)` | Count which token comes after which: `zip(tokens, tokens[1:])` gives each pair. |
| `load(path)` | Read the training text and train on it. |
| `chances(model, token)` | Turn the counts after a token into chances: count divided by the total. |
| `adjust(options, temperature)` | Apply temperature. At zero, give the top word 100 percent. |
| `pick(options, temperature, rng)` | A weighted random choice: `rng.choices(words, weights)`. |
| `generate(model, prompt, ...)` | Predict, pick, add, repeat, until a full stop, an unknown token or `max_tokens`. |

## Commands

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.2

python3 -m venv .venv            # Windows: py -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m tinylm.real_tokens "I was charged twice this month."   # 7 tokens
python -m tinylm.peek "the"                  # the chance of each next token
python -m tinylm.peek "the" 0.5              # the same, at temperature 0.5
python -m tinylm "the river in" 1.0 0        # temperature 1.0, seed 0
python -m tinylm "the river in" 0            # temperature 0: always the top token
pytest                                       # 11 passed

git checkout 0.2-s05             # jump to step 5 of the video
git checkout main                # back to the finished code
```

## The mistake, and the fix

Temperature zero should mean "always take the top token". But `adjust` raises each chance to the power `1 / temperature`, and `1 / 0` has no answer:

```
ZeroDivisionError: float division by zero
```

- **Read the traceback from the bottom up:** the last line says what went wrong, the lines above say where.
- **Catch it:** a test that runs temperature zero with five seeds fails first (step `0.2-s06`).
- **Fix it:** handle zero before dividing (step `0.2-s07`):

```python
def adjust(options, temperature):
    if temperature == 0:
        top = max(options, key=options.get)
        return {top: 1.0}
    ...
```

## The made-up answer

`python -m tinylm "madrid is the capital of" 0` prints `madrid is the capital of france.` Madrid is not in the training text. The model only looks at the last token, `of`, and France came after `of` most often. It wrote what was likely, not what was true. Real models are far better, but the same pull is there.

## Words from this lesson

- **Token:** a piece of text the model reads: a common word, part of a word, or a punctuation mark.
- **Tokenizer:** the program that cuts text into tokens.
- **Vocabulary:** every token a model knows, each with an ID number.
- **Training:** showing a model huge amounts of text so it learns which token tends to come next.
- **Parameters:** the numbers inside a model that training adjusts. Think of them as small dials.
- **Transformer:** the design most language models use today. Its key idea, attention, lets each token look back at the earlier tokens and weigh which ones matter.
- **Context window:** the most tokens a model can take in at once.
- **Temperature:** the dial that controls how random the choice of the next token is.
- **Seed:** a number that fixes the random choices, so a run can be repeated exactly.
- **Hallucination:** a model stating something false as if it were true.
- **Traceback:** Python's report of where an error happened.
- **Dictionary comprehension:** building a dictionary in one line: `{word: count / total for word, count in counts.items()}`.

## Homework

Give the tiny model a longer memory: make it look at the last two tokens instead of one. Change `train`, `generate` and `peek`, and update the tests. Then run `"madrid is the capital of"` again and see if more memory fixes it. The answer is at the start of Lesson 0.3, and on branch `0.2-hw`.

## Your CV line

If you built it yourself and can explain every line, add it under **projects**: *Built a small next-token language model from scratch in Python, with a tokenizer, sampling with temperature, and tests with pytest.* Be ready for the interview question: why do language models make things up?

## Next lesson

Unit 0, Lesson 0.3: Your First Call to an AI Model.
