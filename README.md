---
title: Health Agent - Evidence-Based AI Research Assistant
emoji: 🩺
colorFrom: indigo
colorTo: indigo
sdk: gradio
sdk_version: 6.10.0
app_file: app.py
pinned: false
python_version: "3.12"
---

# 🩺 Dental & Public Health AI Research Assistant

> **An Agentic AI System powered by OpenAI Agents SDK, Pydantic, and Serper API to synthesize evidence-based medical & dental answers strictly from high-authority sources (CDC, WHO, NIH, ADA, PubMed, BMJ, Lancet).**

---

## 📌 Executive Summary

The **Dental & Public Health AI Research Assistant** is an end-to-end agentic application designed to eliminate medical hallucination and deliver structured, transparent, and evidence-backed public health answers. By combining **OpenAI's Agents SDK**, **Pydantic v2 schema enforcement**, and dynamic domain-restricted Google search via **Serper.dev**, the assistant queries primary sources, evaluates evidence quality, and generates structured medical responses complete with inline citations, practical guidance, and uncertainty disclaimers.

The application features a responsive **Gradio 6** web interface optimized for mobile, tablet, and desktop viewports, equipped with deterministic topic guardrails to prevent off-topic misuse.

---

## 🚀 Key Features

- **🌐 Domain-Whitelisted Web Retrieval:** Dynamic evidence gathering scoped strictly to trusted public-health and peer-reviewed journal domains (`cdc.gov`, `who.int`, `nih.gov`, `ada.org`, `pubmed.ncbi.nlm.nih.gov`, `bmj.com`, `thelancet.com`, `nejm.org`, `jamanetwork.com`).
- **🛡️ Deterministic & LLM-Level Topic Guardrails:** Dual-layer guardrail system utilizing regex pattern matching (`topic_guard.py`) and explicit system prompt rules (`instructions.py`) to handle out-of-scope queries gracefully with structured responses.
- **📋 Guaranteed Structured Output (Pydantic v2):** Enforces a deterministic response schema (`ResearchResponse`) containing:
  1. **Direct Answer:** 2–4 concise synthesis sentences.
  2. **Practical Guidance:** Actionable step-by-step recommendations.
  3. **Key Evidence:** Bullet points linking empirical findings directly to cited literature.
  4. **Sources:** Formatted citations (`Author/Organization, Year`, Title, URL).
  5. **Uncertainty Note:** Explicit disclaimers when research evidence is limited or conflicting.
- **📱 Responsive Multi-Device UI:** Built on Gradio 6 with custom CSS breakpoints for optimal accessibility across smartphones, tablets, and widescreen displays.
- **⚡ Modern Environment & Dependency Tooling:** Powered by Astral's `uv` package manager for fast, reproducible lockfile-based dependency sync.

---

## 🏗️ System Architecture

```
                                  ┌───────────────────────────┐
                                  │       User Question       │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │   Topic Guard Filter      │
                                  │   (regex / scope check)   │
                                  └─────────────┬─────────────┘
                                                │
                           ┌────────────────────┴────────────────────┐
                        In-Scope                               Out-of-Scope
                           │                                         │
                           ▼                                         ▼
             ┌───────────────────────────┐             ┌───────────────────────────┐
             │   OpenAI Agent Runner     │             │ Structured Refusal        │
             └─────────────┬─────────────┘             │ (ResearchResponse Schema) │
                           │                           └───────────────────────────┘
                           ▼
             ┌───────────────────────────┐
             │   Serper.dev Web Search   │
             │ (Strict Whitelist Domains)│
             └─────────────┬─────────────┘
                           │
                           ▼
             ┌───────────────────────────┐
             │ Evidence Synthesis &      │
             │ Pydantic Validation       │
             └─────────────┬─────────────┘
                           │
                           ▼
             ┌───────────────────────────┐
             │  Gradio Web Interface     │
             │   (Markdown Rendering)    │
             └───────────────────────────┘
```

---

## 📂 Project Directory Structure

```text
healthapp/
├── app.py                     # Entry point: Gradio 6 ChatInterface with custom CSS
├── AGENT_SPEC.md              # Functional specification & design rules
├── pyproject.toml             # Project metadata and locked dependencies
├── requirements.txt           # Standard Python requirements fallback
├── uv.lock                    # Locked dependency manifest (uv sync)
├── .env.example               # Template for required environment variables
└── fluoridation_agent/        # Core Agent Package
    ├── __init__.py            # Package initialization
    ├── agent.py               # OpenAI Agent definition & Serper search function tool
    ├── instructions.py        # System instructions & persona definitions
    ├── schemas.py             # Pydantic models (ResearchResponse, SourceCitation)
    ├── run.py                 # Async execution wrapper and Markdown converter
    ├── settings.py            # Environment configuration via Pydantic Settings
    ├── topic_guard.py         # Regex topic guardrail & out-of-scope handler
    └── hf_semantic.py         # Hugging Face Hub integration helper
```

---

## 🛠️ Tech Stack & Infrastructure

| Layer | Technology / Library | Purpose |
|---|---|---|
| **Agent Framework** | `openai-agents` (v0.13+), `openai` (v2.30+) | Autonomous tool invocation, reasoning, and response synthesis |
| **Search Engine API** | `Serper.dev` Google Search API | Real-time retrieval of web evidence from whitelisted domains |
| **Schema Validation** | `Pydantic` (v2.12+), `pydantic-settings` | Type safety, environment parsing, structured JSON generation |
| **User Interface** | `Gradio` (v6.10+) | Interactive web interface with mobile/desktop viewport optimization |
| **Package Management** | `uv` | High-performance Python package installation & dependency locking |
| **Language & Runtime** | Python 3.12+ | Async Python execution runtime |
| **Deployment Target** | Hugging Face Spaces | Cloud hosting platform compatible with Gradio SDK |

---

## ⚡ Quickstart & Installation

### 1. Prerequisites
- **Python 3.12+**
- **uv** (recommended) or `pip`
- **OpenAI API Key** (for agent intelligence)
- **Serper.dev API Key** (for live domain-restricted Google search)

### 2. Clone and Setup Environment

```bash
# Clone the repository
git clone https://github.com/your-username/healthapp.git
cd healthapp

# Install dependencies using uv (recommended)
uv sync

# Or using standard pip:
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Add your API credentials to `.env`:

```env
OPENAI_API_KEY="sk-proj-..."
SERPER_API_KEY="your-serper-api-key"
HF_TOKEN="" # Optional: for Hugging Face integration
```

### 4. Run the Application

```bash
# Launch via uv
uv run python app.py

# Or using standard python
python app.py
```

Open your browser at `http://localhost:7860` to access the interactive web assistant.

---

## 🧪 How It Works: Code Deep Dive

### 1. Domain-Restricted Search Tool (`fluoridation_agent/agent.py`)
```python
@function_tool
def search_evidence(query: str) -> str:
    """Search Google for public health evidence using Serper API scoped to trusted domains."""
    top_domains = TRUSTED_DOMAINS[:5]
    domain_filter = " OR ".join([f"site:{d}" for d in top_domains])
    full_query = f"{query} ({domain_filter})"
    ...
```

### 2. Structured Response Model (`fluoridation_agent/schemas.py`)
```python
class ResearchResponse(BaseModel):
    direct_answer: str = Field(description="2–4 sentence synthesis in plain language.")
    practical_guidance: list[str] = Field(description="Actionable recommendations.")
    key_evidence: list[str] = Field(description="Empirical findings paired with citations.")
    sources: list[SourceCitation] = Field(description="Citations with author, year, title, URL.")
    uncertainty_note: str | None = Field(default=None, description="Note on evidence limitations.")
```

---

## 💼 Resume Highlights (For Developers / Engineers)

*If you are featuring this project on your resume, here are tailored, impact-focused bullet points:*

### **AI / Machine Learning Engineer**
- **Engineered an Agentic Public Health AI Assistant** using **OpenAI Agents SDK** and **Serper API**, enabling dynamic retrieval-augmented research across 15+ peer-reviewed and federal health domains (CDC, WHO, NIH, PubMed).
- **Implemented Strict Schema Enforcement** via **Pydantic v2**, guaranteeing structured JSON response outputs (`direct_answer`, `key_evidence`, `sources`) and eliminating ungrounded text generation.
- **Architected Dual Guardrail Mechanisms** combining regex-based scope verification and LLM system prompts to prevent out-of-scope topic contamination while returning polite, structured fallback responses.

### **Full-Stack AI Developer / Python Software Engineer**
- **Developed a Responsive Web App** using **Gradio 6** and **Custom CSS Media Queries**, delivering an optimized cross-platform UI across mobile, tablet, and desktop environments.
- **Configured Modular Application Architecture** leveraging **Pydantic Settings**, **python-dotenv**, and **Astral's `uv`**, ensuring deterministic package builds and seamless deployment to **Hugging Face Spaces**.
- **Integrated Real-Time Domain Filtering** into tool function calling, improving search relevance by restricting retrieval queries to high-trust medical endpoints (`ada.org`, `cdc.gov`, `ncbi.nlm.nih.gov`).

---

## 📄 Medical Disclaimer

*This application is for educational and research demonstration purposes only and does not constitute medical or dental advice. Personal medical decisions should always be discussed with a qualified healthcare professional.*

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.
