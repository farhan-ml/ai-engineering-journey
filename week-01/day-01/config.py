import os
from pathlib import Path

from dotenv import load_dotenv


# Locate the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables from the project root.
load_dotenv(PROJECT_ROOT / ".env")


def get_gemini_api_key() -> str:
    """Retrieve and validate the Gemini API key."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Check your project root .env file."
        )

    return api_key