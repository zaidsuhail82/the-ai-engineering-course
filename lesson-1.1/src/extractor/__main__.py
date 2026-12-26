import sys
from pathlib import Path

from extractor.app import extract
from extractor.gemini_model import gemini_model

email = Path(sys.argv[1]).read_text(encoding="utf-8")
order = extract(email, gemini_model)
print(order)
missing = [name for name, value in order.items() if value is None]
print("Missing:", missing or "nothing")
