import sys
from pathlib import Path

from extractor.app import extract_folder
from extractor.gemini_model import gemini_model

csv_file = Path("orders.csv")
needs_a_person = extract_folder(Path(sys.argv[1]), gemini_model, csv_file)
print(csv_file.read_text(encoding="utf-8"))
print("Needs a person:", needs_a_person or "none")
