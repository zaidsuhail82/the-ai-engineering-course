from extractor.emails import read_email

GOOD = """{"customer": "Tom Becker", "order_number": null,
"item": "green armchair", "quantity": 1, "unit_price": 310.0,
"wants": "find_order"}"""


def read(folder, email, *answers):
    """A stand-in model: it gives these answers, one after the other."""
    path = folder / "email.txt"
    path.write_text(email, encoding="utf-8")
    turns = iter(answers)
    return read_email(path, lambda prompt, schema: next(turns))


def test_a_good_answer_goes_through(tmp_path):
    fields, problem = read(tmp_path, "Where is my chair?", GOOD)
    assert problem is None
    assert fields["unit_price"] == 310.0
    assert fields["order_number"] is None


def test_an_answer_that_is_cut_off_is_a_problem(tmp_path):
    cut_off = '{"customer": "Tom Be'
    fields, problem = read(tmp_path, "Where is my chair?", cut_off, cut_off)
    assert fields == {}
    assert problem


def test_a_price_of_zero_is_a_problem(tmp_path):
    free = GOOD.replace("310.0", "0")
    _, problem = read(tmp_path, "Where is my chair?", free, free)
    assert problem == "unit_price: must be more than zero, or null"


def test_the_model_gets_a_second_try(tmp_path):
    first = GOOD.replace("null", '"C30061"')
    second = GOOD.replace("null", '"C-30061"')
    email = "My order number is 30061, it starts with a C."
    fields, problem = read(tmp_path, email, first, second)
    assert problem is None
    assert fields["order_number"] == "C-30061"


def test_an_order_number_that_is_not_in_the_email_is_a_problem(tmp_path):
    first = GOOD.replace("null", '"A-1048"')
    second = GOOD.replace("null", '"A-10482"')
    _, problem = read(tmp_path, "Order A-1048, a ceramic vase.", first, second)
    assert problem == "order_number: this order number is not in the email"
