import sys
from pathlib import Path

from extractor.app import extract_folder
from extractor.gemini_model import gemini_model

csv_file = Path("orders.csv")
extract_folder(Path(sys.argv[1]), gemini_model, csv_file)
print(csv_file.read_text(encoding="utf-8"))
