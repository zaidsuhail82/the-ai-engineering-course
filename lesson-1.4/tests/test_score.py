from extractor.score import score


def document(app, person, status="done"):
    return {"name": "a.txt", "status": status, "fields": app, "answer": person}


def test_three_things_can_happen():
    result = score([
        document({"quantity": 4}, {"quantity": "4"}),
        document({"quantity": 1}, {"quantity": "3"}),
        document({"quantity": 1}, {"quantity": "3"}, status="review"),
    ])
    assert (result["right"], result["wrong"], result["to_a_person"]) == (1, 1, 1)


def test_nobody_checked_it_so_it_does_not_count():
    assert score([document({"quantity": 1}, None)])["checked"] == 0


def test_the_same_number_written_in_two_ways_is_right():
    assert score([document({"total": 743.4}, {"total": "743.40"})])["right"] == 1
    assert score([document({"order_number": None}, {"order_number": ""})])["right"] == 1


def test_a_mistake_in_a_line_counts():
    app = {"lines": [{"item": "Cotton rope", "unit_price": 6.35}]}
    person = {"lines": [{"item": "Cotton rope", "unit_price": "6.45"}]}
    assert score([document(app, person)])["mistakes"] == [
        {"name": "a.txt", "field": "line 1 unit_price", "app": 6.35, "person": "6.45"}
    ]
