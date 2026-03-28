# Water fluoridation education agent — build spec

This file records **what you are building** and **how to implement it** next. Keep it updated as the product evolves.

## Goal

Build an **AI agent** that:

1. Accepts a user question (natural language).
2. **Collects evidence-based** material on **community water fluoridation** from **trusted sources** (e.g. peer-reviewed public health journals, ADA/oral health advocacy content authored or reviewed by qualified public health dentists).
3. **Answers** the question using that material, with clear attribution to sources.

## Non-goals (unless you explicitly add them)

- Replacing a dentist or physician; include a short disclaimer that this is educational information, not personalized medical advice.
- Scraping paywalled journals without license; prefer open access, publisher summaries, and official public health guidance pages.

## Tech stack (locked for this repo)

| Layer | Choice |
|-------|--------|
| Environment | **uv** (`uv sync`, `uv run`) |
| Agent + LLM | **OpenAI Python SDK** (Agents SDK / Responses API patterns as you prefer) |
| Retrieval / grounding | **OpenAI built-in search / web search tool** (or file search if you later index PDFs) + optional **RAG** with embeddings |
| Schemas / config | **Pydantic** + **pydantic-settings** |
| Optional models / datasets | **Hugging Face** (`huggingface-hub`; add `transformers` / `sentence-transformers` only when you implement local embeddings) |
| UI | **Gradio** |

## Implementation checklist (do in order)

1. **Secrets**: Copy `.env.example` → `.env`, set `OPENAI_API_KEY`. Never commit `.env`.
2. **System prompt**: Define role (public health education), tone (neutral, evidence-based), and requirement to cite sources.
3. **Tools**: Wire **OpenAI web search** (or Responses API tool) so the model can fetch current pages from whitelisted domains you trust (CDC, WHO, ADA, peer-reviewed OA abstracts, etc.). Refine the allowlist in code/config.
4. **Structured I/O**: Use Pydantic models for `UserQuestion`, `AgentAnswer` (fields: `answer_markdown`, `sources: list[SourceCitation]`, optional `confidence_note`).
5. **RAG (optional phase 2)**: Curate PDFs/markdown into a folder; chunk; embed (OpenAI embeddings or HF sentence-transformers); retrieve top-k; pass chunks into the agent context. Use HF Hub for hosting or pulling embedding models if you go local.
6. **Gradio**: Chat or single-question interface; display answer + expandable sources.
7. **Safety**: Refuse non-health off-topic abuse; do not fabricate citations; if evidence is weak, say so.

## Trusted-source strategy

- Start with an **explicit domain allowlist** in config (e.g. `cdc.gov`, `ada.org`, `who.int`, selected journals’ open pages).
- Prefer **primary** guidance and systematic reviews; label advocacy vs. research clearly in citations.

## Commands

```bash
cd /path/to/healthapp
uv sync
cp .env.example .env   # then edit OPENAI_API_KEY
uv run python main.py  # Gradio UI (placeholder until agent is wired)
```

## References in code

- `fluoridation_agent/settings.py` — environment-loaded settings.
- `main.py` — Gradio entry (extend to call your agent).
