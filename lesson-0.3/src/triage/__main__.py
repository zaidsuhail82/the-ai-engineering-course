import sys

from triage.app import run
from triage.fake_model import fake_model

email = " ".join(sys.argv[1:])
print("Send to:", run(email, fake_model))
