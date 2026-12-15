from google import genai
from app.core.config import settings


def generate_response(
    prompt: str,
    system_message: str = "You are a helpful AI assistant.",
    max_tokens: int = 1200,
) -> str:

    if not settings.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing. Check backend/.env")

    client = genai.Client(api_key=settings.GEMINI_API_KEY)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"{system_message}\n\n{prompt}",
            config={
                "temperature": 0.3,
                "max_output_tokens": max_tokens,
            },
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except Exception as error:
        raise RuntimeError(f"Gemini API request failed: {error}") from error

    finally:
        client.close()