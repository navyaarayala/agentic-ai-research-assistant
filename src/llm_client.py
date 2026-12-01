"""Reusable Gemini LLM client with retry and fallback support."""

import os
import time
import logging

from google import genai
from google.genai import errors

logger = logging.getLogger(__name__)


class LLMClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        self.client = genai.Client(api_key=api_key)

        self.models = [
            os.getenv("GEMINI_MODEL", "gemini-3.6-flash"),
            "gemini-3.7-flash",
            "gemini-3.8-flash",
        ]

    def generate(self, prompt: str, max_retries: int = 3) -> str:
        last_error = None

        for model in dict.fromkeys(self.models):
            for attempt in range(max_retries):
                try:
                    response = self.client.models.generate_content(
                        model=model,
                        contents=prompt,
                    )

                    if not response.text:
                        raise RuntimeError("Empty LLM response.")

                    return response.text

                except errors.APIError as exc:
                    last_error = exc

                    if exc.code not in (429, 500, 502, 503, 504):
                        raise

                    logger.warning(
                        "Model %s failed. Attempt %s/%s",
                        model,
                        attempt + 1,
                        max_retries,
                    )

                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)

            logger.warning("Switching to fallback model.")

        raise RuntimeError(
            "All configured LLM models failed."
        ) from last_error
