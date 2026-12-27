# Cheat sheet: Lesson 1.2, Schemas That Catch Bad Answers

## The idea

| Check | It answers | Where |
|---|---|---|
| The schema | Is it the right shape? | the types in the `Order` class |
| The rules | Is this value allowed? | the field validators |
| The source | Is it really in the email? | `is_in_the_email` |
| A person | Everything that still fails | `needs_a_person` |

## Pydantic in five lines

- `class Order(BaseModel):` describes the data. `str | None` means text, or missing.
- `Literal["refund", "cancel"]` allows only those values.
- `Order.model_json_schema()` writes the JSON Schema that you send to the model.
- `Order.model_validate_json(answer, context={"email": email})` reads the answer and checks it.
- `order.model_dump()` turns it back into a dictionary.

## A rule

    @field_validator("order_number")
    def looks_like_ours(cls, value):
        if value and not re.fullmatch(r"[A-Z]-\d{5}", value):
            raise ValueError("an order number looks like A-10482")
        return value

`[A-Z]` is one capital letter, `\d{5}` is five digits. Return the value, change it, or raise `ValueError`.

## Asking again

1. Send the email, the last answer and the problem. Don't just repeat the question.
2. Set a limit (`MAX_TRIES = 2`). Every try costs time and money.
3. After the last try, a person gets it.

## What went wrong in the lesson

- **The model copied our example.** Zoe wrote `A-1048`. Our error message said "an order number looks like
  A-10482", so the model answered `A-10482`, which is another customer's order. An answer that passes the
  rules is not always true. Check it against the source.
- **The check was too strict.** `C-30061` isn't written in Grace's email in one piece. Compare the part that
  can't be made up: the five digits.
- **A pattern inside the schema can hide a problem.** With the pattern in the schema, Ben's real number came
  back as null, three times out of three, with no error.

## Homework

Take the example out of the error message and describe the pattern in words. Run Zoe's email. What does the
model do now? The answer is at the start of Lesson 1.3.

## The business side

- A demo is right most of the time. A product knows when it's wrong.
- A business can already open a chatbot. It pays for an answer it can trust: the rules, the second try, the
  check against the source, and a person for the rest.
- To find a first client, pick one business you know and ask which task they're tired of.

## Your CV

- Skills: "Validating LLM output with Pydantic, with retries and human review".
- Your story, for an interview or a first client: a retry made the model copy an order number out of your own error message, and how you
  caught it.

## Jobs figures in the video

World Economic Forum, Future of Jobs Report 2027, Figure 2.1: what employers expect between 2027 and 2032.
Data entry clerks -26%, AI and machine learning specialists +38%.
https://www.weforum.org/publications/the-future-of-jobs-report-2027/2-jobs-outlook
