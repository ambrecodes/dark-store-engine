# Dark Store Engine

An automated AI product pipeline built with [crewAI](https://crewai.com) and Google Gemini. It discovers viral e-commerce trends, generates product specs, and produces a ready-to-use product catalog entry — fully hands-off.

## How It Works

The engine runs a two-step sequential flow:

1. **Trend Scout** — a Gemini-powered agent scans for high-growth, viral product concepts from online social/search signals.
2. **Creative Director** — takes the identified trend and produces a product title, SEO-optimised description, and an art generation prompt. It calls the [Pollinations.ai](https://pollinations.ai) FLUX cluster to generate a product image, then writes everything to `product_catalog_entry.md`.

## Requirements

- Python `>=3.10, <3.13`
- [uv](https://docs.astral.sh/uv/) (package manager)
- A Google Gemini API key

## Setup

```bash
pip install uv
cd dark_store_engine
crewai install
```

Add your API key to `.env`:

```
GEMINI_API_KEY=your_key_here
```

## Run

```bash
crewai run
```

Output is saved to `product_catalog_entry.md` in the project root.

## Project Structure

```
dark_store_engine/
├── src/dark_store_engine/
│   ├── main.py                        # DarkStoreFlow definition
│   ├── tools.py                       # Image generation tool (Pollinations FLUX)
│   └── crews/content_crew/
│       ├── poem_crew.py               # PoemCrew (content utility crew)
│       └── config/
│           ├── agents.yaml            # Agent roles and backstories
│           └── tasks.yaml             # Task definitions
├── pyproject.toml
└── .env                               # API keys (never commit this)
```

## Configuration

- **Agents** — edit `src/dark_store_engine/crews/content_crew/config/agents.yaml`
- **Tasks** — edit `src/dark_store_engine/crews/content_crew/config/tasks.yaml`
- **Flow logic** — edit `src/dark_store_engine/main.py`

## Tech Stack

- [crewAI](https://docs.crewai.com) — multi-agent orchestration
- [Google Gemini 2.5 Flash](https://ai.google.dev) — LLM for all agents
- [Pollinations.ai](https://pollinations.ai) — free, zero-auth image generation
