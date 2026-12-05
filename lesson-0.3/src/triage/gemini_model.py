"""A real AI model: Google's Gemini, called through the Gemini API."""
from google import genai

MODEL = "gemini-3.5-flash-lite"


def gemini_model(context):
    client = genai.Client()
    interaction = client.interactions.create(model=MODEL, input=context, timeout=30)
    return interaction.output_text or ""
