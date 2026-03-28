"""Hugging Face Hub helpers for future semantic retrieval or curated datasets (optional)."""

from huggingface_hub import HfApi

from fluoridation_agent.settings import get_settings


def hf_api() -> HfApi:
    """Return an `HfApi` client; uses `HF_TOKEN` / settings when set."""
    settings = get_settings()
    if settings.hf_token:
        return HfApi(token=settings.hf_token)
    return HfApi()
