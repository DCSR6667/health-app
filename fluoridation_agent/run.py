"""Run the fluoridation agent and return structured or markdown output."""

from __future__ import annotations

import json
import os

import requests
from agents import Runner

from fluoridation_agent.agent import build_fluoridation_agent
from fluoridation_agent.schemas import ResearchResponse
from fluoridation_agent.settings import get_settings

TRUSTED_DOMAINS = [
    "cdc.gov", "who.int", "nih.gov", "ada.org",
    "pubmed.ncbi.nlm.nih.gov", "ncbi.nlm.nih.gov",
    "hhs.gov", "bmj.com", "nature.com", "nejm.org",
]


def _serper_search(query: str) -> str:
    """Call Serper.dev and return formatted snippets, or empty string on failure."""
    api_key = os.environ.get("SERPER_API_KEY", "")
    if not api_key:
        return ""  # gracefully skip if key missing

    domain_filter = " OR ".join(f"site:{d}" for d in TRUSTED_DOMAINS)
    # Filter only top 5 to avoid query too long issues
    top_domains = TRUSTED_DOMAINS[:5]
    domain_filter = " OR ".join(f"site:{d}" for d in top_domains)
    full_query = f"{query} ({domain_filter})"

    try:
        resp = requests.post(
            "https://google.serper.dev/search",
            headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
            data=json.dumps({"q": full_query, "num": 5}),
            timeout=10,
        )
        resp.raise_for_status()
        results = resp.json().get("organic", [])
        if not results:
            return ""
        lines = []
        for i, r in enumerate(results, 1):
            lines.append(
                f"[{i}] {r.get('title','')}\nURL: {r.get('link','')}\n{r.get('snippet','')}"
            )
        return "\n\n".join(lines)
    except Exception:
        return ""


def apply_openai_key_from_settings() -> None:
    settings = get_settings()
    if settings.openai_api_key:
        os.environ["OPENAI_API_KEY"] = settings.openai_api_key


async def run_fluoridation_query(user_question: str) -> ResearchResponse:
    """Search with Serper, inject results as context, then run the agent."""
    apply_openai_key_from_settings()
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError(
            "Missing API key: set OPENAI_API_KEY in the environment or in a .env file."
        )

    # Fetch search snippets from Serper and inject into the prompt
    snippets = _serper_search(user_question)
    if snippets:
        enriched_question = (
            f"User question: {user_question}\n\n"
            f"--- Web search results from trusted sources ---\n{snippets}\n"
            f"--- End of search results ---\n\n"
            f"Use the search results above to answer the user's question."
        )
    else:
        enriched_question = user_question

    agent = build_fluoridation_agent()
    # Note: run() will call build_fluoridation_agent which should now be tool-less
    result = await Runner.run(agent, enriched_question)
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
