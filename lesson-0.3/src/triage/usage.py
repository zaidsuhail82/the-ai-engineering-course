"""Show how many tokens one email uses: the numbers you are billed for."""
import sys

from google import genai

from triage.app import build_context
from triage.gemini_model import MODEL

email = " ".join(sys.argv[1:])
client = genai.Client()
interaction = client.interactions.create(model=MODEL, input=build_context(email), timeout=30)
print("answer:       ", repr(interaction.output_text))
print("input tokens: ", interaction.usage.total_input_tokens)
print("output tokens:", interaction.usage.total_output_tokens)
print("total tokens: ", interaction.usage.total_tokens)
