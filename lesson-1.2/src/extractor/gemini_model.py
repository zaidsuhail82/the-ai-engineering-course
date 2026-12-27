"""A real AI model: Google's Gemini, called through the Gemini API."""
from google import genai

MODEL = "gemini-3.5-flash-lite"


def gemini_model(prompt, schema):
    client = genai.Client()
    interaction = client.interactions.create(
        model=MODEL,
        input=prompt,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": schema,
        },
        timeout=30,
    )
    return interaction.output_text or ""
