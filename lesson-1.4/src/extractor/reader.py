"""One door for every document: a file goes in, clean fields come out."""
from extractor.emails import read_email
from extractor.invoices import read_invoice


def read_document(path, model):
    read = read_invoice if path.suffix == ".pdf" else read_email
    try:
        fields, problem = read(path, model)
    except Exception as error:  # no internet, no API key, a broken file
        fields, problem = {}, f"could not read it: {error}"
    status = "review" if problem else "done"
    return {"status": status, "fields": fields, "problem": problem}
