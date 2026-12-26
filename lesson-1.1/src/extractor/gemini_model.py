"""A real AI model: Google's Gemini, called through the Gemini API."""
from google import genai

MODEL = "gemini-3.5-flash-lite"


def gemini_model(prompt):
    client = genai.Client()
    interaction = client.interactions.create(model=MODEL, input=prompt, timeout=30)
    return interaction.output_text or ""
