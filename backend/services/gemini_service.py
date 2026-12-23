"""
TripMate AI – Optional Gemini API Service.

Designed so beginners can run the full prototype immediately using curated
sample data, and later plug in a GEMINI_API_KEY in backend/.env to enable
AI-generated enhancements with zero frontend changes.
"""

import json
import logging
from typing import Any, Optional

from config import GEMINI_API_KEY, GEMINI_MODEL

logger = logging.getLogger(__name__)


class GeminiService:
    """Thin, safe wrapper around the Google GenAI SDK with automatic fallback."""

    def __init__(self) -> None:
        self.api_key = GEMINI_API_KEY
        self.model = GEMINI_MODEL
        self._client = None

        if self.api_key:
            try:
                from google import genai  # type: ignore
                self._client = genai.Client(api_key=self.api_key)
                logger.info("Gemini API client initialized with model %s", self.model)
            except ImportError:
                logger.warning(
                    "GEMINI_API_KEY is set, but 'google-genai' is not installed. "
                    "Falling back to curated sample data."
                )
            except Exception as exc:
                logger.warning("Could not initialize Gemini client: %s", exc)

    def is_configured(self) -> bool:
        """Return True only when a live Gemini client is ready to use."""
        return self._client is not None

    def get_mode(self) -> str:
        """Return human-friendly mode string for UI badges."""
        return "gemini" if self.is_configured() else "sample"

    def enhance_summary(self, context: dict[str, Any]) -> Optional[str]:
        """
        Ask Gemini for a crisp, friendly personalized trip overview.
        Returns None when Gemini is unavailable so the caller uses sample text.
        """
        if not self.is_configured():
            return None

        prompt = (
            "You are TripMate AI, a warm and concise travel planner. "
            "Write a 2-sentence personalized welcome summary for this trip plan "
            "using Indian Rupees (₹) where relevant. No markdown bullets.\n"
            f"Trip context JSON: {json.dumps(context, ensure_ascii=False)}"
        )

        try:
            response = self._client.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            text = (getattr(response, "text", "") or "").strip()
            return text or None
        except Exception as exc:
            logger.warning("Gemini summary generation failed; using fallback. Error: %s", exc)
            return None
