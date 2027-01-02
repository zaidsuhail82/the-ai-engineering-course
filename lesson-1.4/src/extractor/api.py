"""The API: everything our screen, or any other program, can ask the app to do."""
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from extractor.database import Database
from extractor.gemini_model import gemini_model
from extractor.reader import read_document
from extractor.score import score

WEB = Path(__file__).parent / "web"


def create_app(model=gemini_model, data=Path("data")):
    data.mkdir(exist_ok=True)
    database = Database(data / "extractor.db")
    app = FastAPI(title="Extractor")

    def file_of(doc_id):
        return next(data.glob(f"{doc_id}.*"), None)

    def read(doc_id):
        database.save_result(doc_id, read_document(file_of(doc_id), model))

    @app.post("/documents", status_code=202)
    def upload(file: UploadFile, background: BackgroundTasks):
        kind = Path(file.filename).suffix.lower()
        if kind not in (".txt", ".pdf"):
            raise HTTPException(415, "Only .txt and .pdf files, please.")
        doc_id = database.add(file.filename)
        (data / f"{doc_id}{kind}").write_bytes(file.file.read())
        background.add_task(read, doc_id)
        return {"id": doc_id, "status": "reading"}

    @app.get("/documents")
    def documents():
        return database.all()

    @app.get("/documents/{doc_id}/file")
    def original(doc_id: int):
        path = file_of(doc_id)
        if path is None:
            raise HTTPException(404, "There is no document with this number.")
        return FileResponse(path)

    @app.put("/documents/{doc_id}/answer")
    def save_answer(doc_id: int, answer: dict):
        database.save_answer(doc_id, answer)
        return {"saved": doc_id}

    @app.get("/score")
    def get_score():
        return score(database.all())

    @app.post("/read-again", status_code=202)
    def read_again(background: BackgroundTasks):
        for document in database.all():
            database.read_again(document["id"])
            background.add_task(read, document["id"])
        return {"status": "reading"}

    app.mount("/", StaticFiles(directory=WEB, html=True))
    return app
