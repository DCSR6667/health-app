"""OpenAI Agents SDK agent: web search over trusted domains + structured output."""

import os
import requests
import json
from agents import Agent, function_tool

from fluoridation_agent.instructions import SYSTEM_INSTRUCTIONS
from fluoridation_agent.schemas import ResearchResponse

# Domains aligned with ADA, CDC, WHO, NIH, and major peer-reviewed outlets (search snippets/abstracts).
TRUSTED_DOMAINS: list[str] = [
    "cdc.gov",
    "who.int",
    "nih.gov",
    "ada.org",
    "pubmed.ncbi.nlm.nih.gov",
    "ncbi.nlm.nih.gov",
    "hhs.gov",
    "bmj.com",
    "nature.com",
    "nejm.org",
    "thelancet.com",
    "jamanetwork.com",
    "academic.oup.com",
    "sciencedirect.com",
    "springer.com",
    "wiley.com",
]

@function_tool
def search_evidence(query: str) -> str:
    """
    Search Google for public health and dental evidence using the Serper.dev API.
    Always use this tool to find facts.
    """
    api_key = os.environ.get("SERPER_API_KEY")
    if not api_key:
        return "Error: SERPER_API_KEY environment variable is missing. Tell the user to add it."

    # Construct query scoped strictly to trusted domains to emulate WebSearchToolFilters
    # Google limits OR clauses. 10 is very safe. We'll grab the most common ones.
    top_domains = TRUSTED_DOMAINS[:10]
    domain_filter = " OR ".join([f"site:{d}" for d in top_domains])
    full_query = f"{query} ({domain_filter})"

    url = "https://google.serper.dev/search"
    payload = json.dumps({
        "q": full_query,
        "num": 10
    })
    headers = {
        'X-API-KEY': api_key,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.request("POST", url, headers=headers, data=payload)
        response.raise_for_status()
        data = response.json()
        
        results = data.get("organic", [])
        if not results:
            return "No reliable results found on trusted domains."
            
        snippets = []
        for i, res in enumerate(results):
            title = res.get('title', 'Unknown Title')
            link = res.get('link', '#')
            snippet = res.get('snippet', '')
            snippets.append(f"[{i+1}] {title}\nURL: {link}\nSummary: {snippet}")
            
        return "\n\n".join(snippets)
    except Exception as e:
        return f"Error executing Serper search: {str(e)}"

def build_fluoridation_agent() -> Agent:
    return Agent(
        name="Public health fluoridation assistant",
        instructions=SYSTEM_INSTRUCTIONS,
        tools=[search_evidence],
        output_type=ResearchResponse,
    )
