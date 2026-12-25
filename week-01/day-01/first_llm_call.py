
import sys
import time

from google import genai
from google.genai import types
from google.genai.errors import APIError, ClientError, ServerError

from config import get_gemini_api_key


# --------------------------------------------------
# 1. Configure HTTP retry behavior
# --------------------------------------------------

http_options = types.HttpOptions(
    retry_options=types.HttpRetryOptions(
        attempts=3,
        initial_delay=1.0,
        max_delay=8.0,
        exp_base=2.0,
        jitter=1.0,
    )
)


# --------------------------------------------------
# 2. Initialize Gemini client
# --------------------------------------------------

client = genai.Client(
    api_key=get_gemini_api_key(),
    http_options=http_options,
)


# --------------------------------------------------
# 3. Define the AI request
# --------------------------------------------------

def generate_response() -> None:
    """Send a prompt to Gemini and display its response and usage."""

    prompt = (
        "Explain why software testing is important in AI applications. "
        "Use a short paragraph."
    )

    start_time = time.perf_counter()

    try:
        response = client.interactions.create(
            model="gemini-helium",
            input=prompt,
            generation_config={
                "temperature": 0.1,
                "max_output_tokens": 1024,
            },
            automatic_continuation=True,
            timeout=30_000,
        )

    except ClientError as error:
        print("\nClient-side API error.")
        print("HTTP status:", error.status)
        print("Details:", error.message)

        if error.status == 400:
            print("Check the request parameters.")
        elif error.status == 401:
            print("Authentication failed. Check API credentials.")
        elif error.status == 403:
            print("Access denied. Check API permissions.")
        elif error.status == 429:
            print("Rate limit or quota exceeded.")

        sys.exit(1)

    except ServerError as error:
        print("\nGemini server error.")
        print("HTTP status:", error.status)
        print("Details:", error.message)
        print("The provider may be temporarily unavailable.")
        sys.exit(1)

    except APIError as error:
        print("\nGemini API error.")
        print("HTTP status:", error.status)
        print("Details:", error.message)
        sys.exit(1)

    except Exception as error:
        print("\nUnexpected application error.")
        print(f"{type(error).__name__}: {error}")
        sys.exit(1)

    finally:
        client.close()

    # --------------------------------------------------
    # 4. Calculate response latency
    # --------------------------------------------------

    end_time = time.perf_counter()
    latency = end_time - start_time

    print(f"\nResponse latency: {latency:.2f} seconds")

    # --------------------------------------------------
    # 5. Display model response
    # --------------------------------------------------

    print("\nInteraction status:", response.status)

    print("\nGemini Response:\n")
    print(response.output_text)

    # --------------------------------------------------
    # 6. Display API token usage
    # --------------------------------------------------

    usage = response.usage

    print("\n--- API Usage Report ---")
    print(f"Input tokens: {usage.total_input_tokens}")
    print(f"Output tokens: {usage.total_output_tokens}")
    print(f"Thought tokens: {usage.total_thought_tokens}")
    print(f"Total tokens: {usage.total_tokens}")
    print(f"Cached tokens: {usage.total_cached_tokens}")
    print(f"Tool-use tokens: {usage.total_tool_use_tokens}")


# --------------------------------------------------
# 7. Application entry point
# --------------------------------------------------

if __name__ == "__main__":
    generate_response()
