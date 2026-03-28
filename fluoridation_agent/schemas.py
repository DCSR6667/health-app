from pydantic import BaseModel, Field


class SourceCitation(BaseModel):
    """Single cited source in (Author/Organization, Year) style."""

    author_or_organization: str = Field(
        description="Author, journal, or organization name as used in the citation.",
    )
    year: str | int | None = Field(
        default=None,
        description="Publication or revision year when known.",
    )
    title: str = Field(default="", description="Title or document name.")
    url: str = Field(default="", description="Canonical URL when available.")


class ResearchResponse(BaseModel):
    """Structured answer aligned with OUTPUT STRUCTURE in instructions."""

    direct_answer: str = Field(
        description=(
            "Direct answer: 2–4 short sentences, plain language, no jargon or filler."
        ),
    )
    practical_guidance: list[str] = Field(
        default_factory=list,
        description="2–4 actionable points: what the user should actually do.",
    )
    key_evidence: list[str] = Field(
        default_factory=list,
        description="2–4 bullets: each one strong finding plus citation.",
    )
    sources: list[SourceCitation] = Field(
        default_factory=list,
        description="2–4 high-quality citations; format (Organization/Author, Year) plus title/URL when available.",
    )
    uncertainty_note: str | None = Field(
        default=None,
        description="Optional note when evidence is limited, mixed, or conflicting.",
    )

    def as_markdown(self) -> str:
        """Render the structured response for Gradio / chat display."""
        lines: list[str] = [
            "### 1. Direct answer",
            self.direct_answer,
            "",
            "### 2. Practical guidance",
        ]
        if self.practical_guidance:
            for item in self.practical_guidance:
                lines.append(f"- {item}")
        else:
            lines.append("- *(No guidance listed.)*")
        lines.extend(["", "### 3. Key evidence"])
        if self.key_evidence:
            for item in self.key_evidence:
                lines.append(f"- {item}")
        else:
            lines.append("- *(No bullet list provided.)*")
        lines.extend(["", "### 4. Sources"])
        if self.sources:
            for s in self.sources:
                yr = f", {s.year}" if s.year is not None else ""
                cite = f"({s.author_or_organization}{yr})"
                title_part = f" *{s.title}*" if s.title else ""
                url_part = f" — {s.url}" if s.url else ""
                lines.append(f"- {cite}{title_part}{url_part}")
        else:
            lines.append("- *(No sources listed.)*")
        if self.uncertainty_note:
            lines.extend(["", "### Note on uncertainty", self.uncertainty_note])
        return "\n".join(lines)


# Backward-compatible alias for earlier sketches
class AgentAnswer(BaseModel):
    answer_markdown: str
    sources: list[SourceCitation] = Field(default_factory=list)
    confidence_note: str | None = None
