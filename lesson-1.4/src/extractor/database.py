"""The database: every document, what the AI read, and what a person says is right."""
import json
import sqlite3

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
        self.connection = sqlite3.connect(
            path, autocommit=True, check_same_thread=False
        )
        self.connection.row_factory = sqlite3.Row
        self.run(TABLE)

    def run(self, command, values=()):
        return self.connection.execute(command, values)

    def add(self, name):
        row = self.run(
            "INSERT INTO documents (name, status) VALUES (?, 'reading')",
            [name],
        )
        return row.lastrowid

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

    def all(self):
        documents = []
        for row in self.run("SELECT * FROM documents ORDER BY id"):
            document = dict(row)
            document["fields"] = json.loads(row["fields"] or "{}")
            document["answer"] = json.loads(row["answer"] or "null")
            documents.append(document)
        return documents
