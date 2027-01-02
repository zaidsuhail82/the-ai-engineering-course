"""The database: every document, what the AI read, and what a person says is right."""
import json
import sqlite3
from contextlib import closing

TABLE = """
CREATE TABLE IF NOT EXISTS documents (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    status  TEXT NOT NULL,
    fields  TEXT,
    problem TEXT,
    answer  TEXT
)
"""


class Database:
    def __init__(self, path):
        self.path = path
        self.run(TABLE)

    def run(self, command, values=()):
        """Every call opens its own connection, so two uploads can't mix."""
        with closing(sqlite3.connect(self.path, autocommit=True)) as connection:
            connection.row_factory = sqlite3.Row
            return connection.execute(command, values).fetchall()

    def add(self, name):
        [row] = self.run(
            "INSERT INTO documents (name, status) VALUES (?, 'reading') RETURNING id",
            [name],
        )
        return row["id"]

    def save_result(self, doc_id, result):
        self.run(
            "UPDATE documents SET status = ?, fields = ?, problem = ? WHERE id = ?",
            [result["status"], json.dumps(result["fields"]), result["problem"], doc_id],
        )

    def save_answer(self, doc_id, answer):
        self.run(
            "UPDATE documents SET answer = ? WHERE id = ?",
            [json.dumps(answer), doc_id],
        )

    def read_again(self, doc_id):
        self.run("UPDATE documents SET status = 'reading' WHERE id = ?", [doc_id])

    def all(self):
        documents = []
        for row in self.run("SELECT * FROM documents ORDER BY id"):
            document = dict(row)
            document["fields"] = json.loads(row["fields"] or "{}")
            document["answer"] = json.loads(row["answer"] or "null")
            documents.append(document)
        return documents
