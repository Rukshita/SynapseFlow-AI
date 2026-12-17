
import time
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
        for attempt in range(3):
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
                error_message = str(error)

                is_temporary = (
                    "503" in error_message
                    or "UNAVAILABLE" in error_message
                    or "429" in error_message
                    or "RESOURCE_EXHAUSTED" in error_message
                )

                if is_temporary and attempt < 2:
                    wait_time = 2 ** (attempt + 1)
                    print(
                        f"Gemini temporarily unavailable. "
                        f"Retrying in {wait_time} seconds..."
                    )
                    time.sleep(wait_time)
                    continue

                raise RuntimeError(
                    f"Gemini API request failed: {error}"
                ) from error

    finally:
        client.close()
