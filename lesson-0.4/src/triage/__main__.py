import sys

from triage.app import run
from triage.gemini_model import MODEL, gemini_model

email = " ".join(sys.argv[1:])
print("Send to:", run(email, gemini_model, model_name=MODEL))
