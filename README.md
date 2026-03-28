---
title: Health App
emoji: 🐠
colorFrom: gray
colorTo: yellow
sdk: gradio
sdk_version: 6.10.0
python_version: "3.12"
app_file: app.py
pinned: false
---

# Health App

An AI-powered research assistant that searches trusted public-health sources (CDC, WHO, NIH, ADA, PubMed) and returns structured, evidence-based answers.

## Required Secrets

Go to **Settings → Repository secrets** and add:

| Secret | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key (powers the AI model) |
| `SERPER_API_KEY` | Your free Serper.dev key (powers Google search) |
