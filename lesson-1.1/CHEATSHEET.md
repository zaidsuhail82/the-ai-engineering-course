# Lesson 1.1 cheat sheet: Messy Text to Clean Data

**The AI Engineering Course, Unit 1: The Extractor**

Messy emails go in, one clean table comes out. The schema sets the shape, null keeps it honest, and anything the app can't read goes to a person.

## The words

- **Field:** one piece of information with a name, like `quantity`.
- **JSON:** the usual way to pass fields between programs. Names on the left, values on the right. Text goes in quotes, numbers don't.
- **Code fence:** three backticks around code. It looks nice in a chat window, and it breaks `json.loads`.
- **Schema:** a description of your data: which fields it has, and what type each field is.
- **JSON Schema:** the standard way to write one.
- **Types:** `string` is text, `integer` is a whole number, `number` can have decimals, `object` is names with values.
- **`required`:** every field in this list must be in the answer.
- **Structured output:** you send the schema with the request, and every token that would break the shape is taken off the model's list.
- **`null`:** JSON's word for no value. In Python it becomes `None`.
- **CSV:** comma-separated values. One line for each row, and any spreadsheet can open it.

## Why not just ask for JSON?

We ran the same email twice, with the same code and the same model:

| Run | `unit_price` | `quantity * unit_price` |
|---|---|---|
| 1 | `48.50` (a number) | `97.0` |
| 2 | `"£48.50"` (text) | `£48.50£48.50` |

Text times two is the same text, twice. Nothing crashes, and the answer is wrong.

## The schema

```python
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
```

Send it with the request:

```python
interaction = client.interactions.create(
    model=MODEL,
    input=prompt,
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": schema,
    },
    timeout=30,
)
```

## The rule

**If a value can be missing in the text, the schema has to let it be missing.**

Lucy never says what she paid. With `"type": "number"`, the model has to write a number, so it wrote `0.0`. Tom can't find his order number, so the model wrote `unknown`. With `null` in the list, both come out as `None`, and the app says so:

```python
missing = [name for name, value in order.items() if value is None]
```

A schema fixes the **shape**. It doesn't check that the values are **true**. That's the next lesson.

## When it still goes wrong

An answer can be cut off halfway, or the call can fail. One bad email must not stop the folder:

```python
def extract(email, model):
    try:
        return json.loads(model(build_prompt(email), SCHEMA))
    except Exception as problem:
        print("Could not read this one:", repr(problem))
        return None
```

In the loop, `None` means the file goes on the list for a person, and `continue` goes to the next file.

## Test three versions of Python (last lesson's homework)

```yaml
    strategy:
      matrix:
        python-version: ["3.11", "3.12", "3.13"]
```

and in the setup-python step: `python-version: ${{ matrix.python-version }}`. Keep the quotes. Without them YAML reads 3.10 as the number 3.1.

## Homework

Add one more field: what the customer wants (a refund, a replacement, to cancel, or to find a lost order). Add it to the schema and run all five emails. The answer is at the start of Lesson 1.2.

## Your CV

Under skills: **Structured data extraction with LLMs, JSON Schema and the Gemini API**

Interview story: a required field made the model write a price of zero. I let the field be null, and the app now lists what's missing.

## Read more

- Structured output in the Gemini API: https://ai.google.dev/gemini-api/docs/structured-output
- JSON Schema: https://json-schema.org/understanding-json-schema/
- `csv.DictWriter`: https://docs.python.org/3/library/csv.html#csv.DictWriter
- Matrix jobs in GitHub Actions: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations
