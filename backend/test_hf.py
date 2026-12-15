from app.services.llm_service import generate_response

try:
    print("Testing Gemini connection...")

    response = generate_response(
        "Introduce yourself in two sentences."
    )

    print("\nSUCCESS! Gemini response:")
    print(response)

except Exception as error:
    print("\nCONNECTION FAILED:")
    print(error)