"""Shared model and environment configuration for ticket_router."""

import os

from dotenv import load_dotenv
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

DEFAULT_MODEL_NAME = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")


def get_model() -> LiteLlm:
    """Return the configured LiteLlm OpenAI model wrapper."""
    return LiteLlm(model=DEFAULT_MODEL_NAME)
