"""Run the fluoridation agent and return structured or markdown output."""

from __future__ import annotations

import os

from agents import Runner

from fluoridation_agent.agent import build_fluoridation_agent
from fluoridation_agent.schemas import ResearchResponse
from fluoridation_agent.settings import get_settings
from fluoridation_agent.topic_guard import is_dental_fluoride_topic, scope_refusal_response


def apply_openai_key_from_settings() -> None:
    settings = get_settings()
    if settings.openai_api_key:
        os.environ["OPENAI_API_KEY"] = settings.openai_api_key


async def run_fluoridation_query(user_question: str) -> ResearchResponse:
    """Execute the agent with web search and return a structured research response."""
    # if not is_dental_fluoride_topic(user_question):
    #     return scope_refusal_response()

    apply_openai_key_from_settings()
    settings = get_settings()
    if not settings.openai_api_key and not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError(
            "Missing API key: set OPENAI_API_KEY in the environment or in a .env file."
        )

    agent = build_fluoridation_agent()
    result = await Runner.run(agent, user_question)
    out = result.final_output
    if isinstance(out, ResearchResponse):
        return out
    if isinstance(out, dict):
        return ResearchResponse.model_validate(out)
    raise RuntimeError(f"Unexpected agent output type: {type(out)!r}")


async def run_fluoridation_query_markdown(user_question: str) -> str:
    """Run the agent and return markdown suitable for chat display."""
    r = await run_fluoridation_query(user_question)
    return r.as_markdown()
