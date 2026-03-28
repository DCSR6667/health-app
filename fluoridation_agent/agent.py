"""OpenAI Agents SDK agent: structured output with Serper-powered search context."""

from agents import Agent

from fluoridation_agent.instructions import SYSTEM_INSTRUCTIONS
from fluoridation_agent.schemas import ResearchResponse


def build_fluoridation_agent() -> Agent:
    return Agent(
        name="Public health research assistant",
        instructions=SYSTEM_INSTRUCTIONS,
        output_type=ResearchResponse,
    )
