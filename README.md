---
title: Health Agent
emoji: 📊
colorFrom: indigo
colorTo: indigo
sdk: gradio
sdk_version: 6.10.0
app_file: app.py
pinned: false
python_version: "3.12"
---

# Health Agent

An AI-powered research assistant that searches trusted public-health sources (CDC, WHO, NIH, ADA, PubMed) and returns structured, evidence-based answers.

## Required Secrets

Go to the Space's **Settings → Repository secrets** and add:

| Secret | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key (powers the AI model) |
| `SERPER_API_KEY` | Your free Serper.dev key (powers Google search) |
