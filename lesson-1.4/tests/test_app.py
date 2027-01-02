from extractor.app import extract, extract_folder
from extractor.order import Order

GOOD = """{"customer": "Tom Becker", "order_number": null,
"item": "green armchair", "quantity": 1, "unit_price": 310.0,
"wants": "find_order"}"""


def model_that_says(text):
    return lambda prompt, schema: text


def test_good_answer_becomes_data():
    order = extract("Where is my chair?", model_that_says(GOOD))
    assert order.quantity == 1
    assert order.unit_price == 310.0


def test_missing_order_number_stays_missing():
    order = extract("Where is my chair?", model_that_says(GOOD))
    assert order.order_number is None


def test_every_field_can_be_missing():
    empty = dict.fromkeys(Order.model_fields)
    assert Order(**empty).unit_price is None


def test_cut_off_answer_goes_to_a_person():
    order = extract("Where is my chair?", model_that_says('{"customer": "Tom Be'))
    assert order is None


def test_one_bad_email_does_not_stop_the_rest(tmp_path):
    (tmp_path / "a.txt").write_text("broken")
    (tmp_path / "b.txt").write_text("fine")

    def model(prompt, schema):
        return GOOD if "fine" in prompt else "Sorry, I can't read that."

    csv_file = tmp_path / "orders.csv"
    assert extract_folder(tmp_path, model, csv_file) == ["a.txt"]
    assert "Tom Becker" in csv_file.read_text()


def test_a_price_of_zero_is_refused():
    order = extract("Where is my chair?", model_that_says(GOOD.replace("310.0", "0")))
    assert order is None


def model_that_says_in_turn(*answers):
    turns = iter(answers)
    return lambda prompt, schema: next(turns)


def test_the_model_gets_a_second_try():
    email = "My order number is 30061, it starts with a C."
    first = GOOD.replace("null", '"C30061"')
    second = GOOD.replace("null", '"C-30061"')
    order = extract(email, model_that_says_in_turn(first, second))
    assert order.order_number == "C-30061"


def test_a_made_up_order_number_goes_to_a_person():
    email = "Order A-1048, a ceramic vase."
    first = GOOD.replace("null", '"A-1048"')
    second = GOOD.replace("null", '"A-10482"')
    assert extract(email, model_that_says_in_turn(first, second)) is None
