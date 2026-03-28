"""Gradio UI for the fluoridation public health research assistant (OpenAI Agents + web search)."""

from __future__ import annotations

import os
from dotenv import load_dotenv

# Ensure .env is explicitly loaded before any agents SDK code is initialized
load_dotenv(override=True)

import gradio as gr
from gradio.themes import Ocean
from gradio.themes.utils import colors, fonts

from fluoridation_agent.run import run_fluoridation_query_markdown

DISCLAIMER = (
    "Educational information only — not medical or dental advice. "
    "Consult a qualified professional for personal decisions."
)

APP_CSS = """
/* BASE STYLES (Smartphones) */
/* Optimized for small screens to prevent squeezing */
.gradio-container * {
    font-size: 0.95rem !important;
}
.message {
    line-height: 1.45 !important;
    border-radius: 10px !important;
}
.prose h3 {
    font-size: 1.1rem !important;
    margin-top: 1rem !important;
    margin-bottom: 0.4rem !important;
}

/* TABLET STYLES (iPads, slightly larger screens) */
@media (min-width: 640px) {
    .gradio-container * {
        font-size: 1.05rem !important;
    }
    .message {
        line-height: 1.5 !important;
        border-radius: 12px !important;
    }
    .prose h3 {
        font-size: 1.25rem !important;
        margin-top: 1.2rem !important;
        margin-bottom: 0.5rem !important;
    }
}

/* LAPTOP & DESKTOP STYLES (Widescreens) */
@media (min-width: 1024px) {
    .gradio-container * {
        font-size: 1.4rem !important;
    }
    .message {
        line-height: 1.7 !important;
        border-radius: 14px !important;
    }
    textarea {
        font-size: 1.4rem !important;
    }
    .prose h3 {
        font-size: 1.8rem !important;
        margin-top: 1.8rem !important;
        margin-bottom: 1rem !important;
    }
}
"""

async def chat_fn(message: str, history: list) -> str:
    text = (message or "").strip()
    if not text:
        return ""
    try:
        return await run_fluoridation_query_markdown(text)
    except Exception as exc:
        return f"**Error:** {exc}"


def main() -> None:
    # Like/Dislike require flagging_mode="manual" (default env is "never").
    chatbot = gr.Chatbot(
        height=520,
        resizable=True,
        placeholder=(
            "Answers cite trusted public-health sources (CDC, WHO, NIH, ADA, journals). "
            "Ask a question below."
        ),
        buttons=["copy", "copy_all"],
        layout="bubble",
    )
    textbox = gr.Textbox(
        placeholder="Ask about community water fluoridation, safety, or evidence…",
        lines=3,
        max_lines=14,
        show_label=False,
        submit_btn="Send",
        stop_btn=True,
    )

    demo = gr.ChatInterface(
        fn=chat_fn,
        chatbot=chatbot,
        textbox=textbox,
        title="Dental & fluoride research assistant",

        examples=[
            "What is community water fluoridation and why is it used?",
            "What does CDC guidance say about fluoride levels in drinking water?",
            "What does the evidence say about fluoride safety for children?",
        ],
        example_labels=[
            "Basics",
            "CDC guidance",
            "Children & safety",
        ],
        fill_width=True,
        submit_btn="Send",
        stop_btn=True,
        flagging_mode="manual",
        autofocus=True,
    )
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        css=APP_CSS,
        inbrowser=True,
        show_error=True
    )


if __name__ == "__main__":
    main()
