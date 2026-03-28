"""Detect whether a user question is in scope (dental health and/or fluoride)."""

from __future__ import annotations

import re

from fluoridation_agent.schemas import ResearchResponse

# Must relate to dentistry/oral health and/or fluoride. Case-insensitive word boundaries.
_SCOPE_PATTERN = re.compile(
    r"""
    \b(
        fluoride|fluoridation|fluoridate|fluorosis|fluorapatite|fluorine
        |dental|dentist|dentistry|dentition
        |tooth|teeth|molar|incisor|canine
        |cavity|cavities|caries|enamel|decay
        |oral\s+health|oral\s+hygiene|oral\s+care
        |gingivitis|periodont|gum\s+disease|plaque|tartar
        |hygienist
        |toothpaste|mouthwash|varnish
        |community\s+water\s+fluoridation|water\s+fluoridation|\bcwf\b
        |braces|orthodont
    )\b
    """,
    re.IGNORECASE | re.VERBOSE,
)


def is_dental_fluoride_topic(text: str) -> bool:
    """Return True if the message appears to be about dental health and/or fluoride."""
    if not text or not str(text).strip():
        return False
    return bool(_SCOPE_PATTERN.search(text))


def scope_refusal_response() -> ResearchResponse:
    """Structured reply when the question is outside dental / fluoride scope."""
    return ResearchResponse(
        direct_answer=(
            "This assistant only answers questions about **dental health** and **fluoride** "
            "(for example: community water fluoridation, fluoride safety, toothpaste or "
            "varnish, cavities, enamel, gum disease, oral health, and related guidance from "
            "public health and dental organizations). "
            "Your question does not look like it fits that scope."
        ),
        practical_guidance=[
            "Rephrase your question to mention fluoride and/or a dental or oral-health topic.",
            "Examples: water fluoridation safety, fluoride levels, cavities, or ADA/CDC oral health guidance.",
        ],
        key_evidence=[],
        sources=[],
        uncertainty_note=None,
    )
