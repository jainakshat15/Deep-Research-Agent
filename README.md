# Deep Research Agent

A research team of agents: parallel web searches, planner with structured outputs, Asyncio concurrency, Gradio dashboard, and optional guardrails.

## Features

- **Planner agent** – Structured output (Pydantic) for a list of web searches
- **Search agents** – Parallel web search via OpenAI Agents `WebSearchTool`
- **Website scraper agent** – Fetches and summarizes URLs you provide
- **Writer agent** – Cohesive markdown report from evidence
- **Email agent** – Sends the report via SendGrid (HTML)
- **Gradio UI** – Run research with a topic and optional URLs

## Setup

### 1. Prerequisites

- Python 3.10+
- [UV](https://docs.astral.sh/uv/) (recommended) or pip

### 2. Install

```bash
cd deep-research-agent
uv sync
```

### 3. Environment

```bash
cp .env.example .env
```

- `OPENAI_API_KEY` – Your OpenAI API key
- `SENDGRID_API_KEY` – SendGrid API key (for emailing the report)
- `SENDGRID_FROM_EMAIL` / `SENDGRID_TO_EMAIL` – Verified sender and recipient (or edit `email_agent.py`)

### 4. Run

```bash
uv run python app.py
```

Open the Gradio URL and enter a research query; optionally add URLs to include in the report.

## Project structure

```
deep-research-agent/
├── README.md
├── pyproject.toml
├── .env.example
├── app.py                  # Gradio UI
├── research_manager.py     # Orchestrator
├── planner_agent.py
├── search_agent.py
├── writer_agent.py
├── email_agent.py
└── website_scraper_agent.py
```

## License

MIT
