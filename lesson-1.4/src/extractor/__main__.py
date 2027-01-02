"""python -m extractor starts the app."""
import uvicorn

from extractor.api import create_app


def main():
    uvicorn.run(create_app(), host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
