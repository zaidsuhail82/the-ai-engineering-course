"""A real AI model: Google's Gemini, called through the Gemini API."""
import base64

from google import genai

MODEL = "gemini-3.5-flash-lite"


def gemini_model(prompt, schema, pdf=None):
    parts = [{"type": "text", "text": prompt}]
    if pdf:
        parts.append({
            "type": "document",
            "mime_type": "application/pdf",
            "data": base64.b64encode(pdf).decode(),
        })

    client = genai.Client()
    interaction = client.interactions.create(
        model=MODEL,
        input=parts,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": schema,
        },
        timeout=30,
    )
    return interaction.output_text or ""
