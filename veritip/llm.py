from veritip.config import settings


def generate_gemini_text(prompt: str) -> str:
    """Generate text with the current Google Gen AI SDK."""
    from google import genai

    with genai.Client(api_key=settings.GEMINI_API_KEY) as client:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )

    return (response.text or "").strip()
