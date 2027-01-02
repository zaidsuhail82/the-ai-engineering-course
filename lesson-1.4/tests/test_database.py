from concurrent.futures import ThreadPoolExecutor

from extractor.database import Database


def test_it_remembers_after_a_restart(tmp_path):
    database = Database(tmp_path / "test.db")
    doc_id = database.add("09_omar.txt")
    database.save_result(doc_id, {"status": "done", "fields": {"quantity": 1}, "problem": None})
    database.save_answer(doc_id, {"quantity": "3"})

    after_a_restart = Database(tmp_path / "test.db")
    [document] = after_a_restart.all()
    assert document["name"] == "09_omar.txt"
    assert document["fields"] == {"quantity": 1}
    assert document["answer"] == {"quantity": "3"}


def test_a_strange_file_name_is_only_a_name(tmp_path):
    database = Database(tmp_path / "test.db")
    database.add("x', 'done'); DROP TABLE documents; --.txt")
    assert len(database.all()) == 1


def test_uploads_at_the_same_time_do_not_mix(tmp_path):
    database = Database(tmp_path / "test.db")
    names = [f"{number}.txt" for number in range(200)]

    with ThreadPoolExecutor(8) as eight_at_once:
        ids = list(eight_at_once.map(database.add, names))

    saved = {document["id"]: document["name"] for document in database.all()}
    assert saved == dict(zip(ids, names))
