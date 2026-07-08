# PaperTrail RAG

PaperTrail RAG is an adapted agentic retrieval-augmented generation system for collecting, indexing, searching, and asking questions about arXiv papers. It combines a FastAPI backend, OpenSearch hybrid retrieval, automated Airflow ingestion, LLM-powered answer generation, and optional observability and messaging integrations.

This repository is adapted from [sourangshupal/Agentic-RAG-project](https://github.com/sourangshupal/Agentic-RAG-project). The original MIT License and copyright notice are preserved in [LICENSE](LICENSE).

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![OpenSearch](https://img.shields.io/badge/OpenSearch-2.19-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

The application curates academic papers from arXiv and makes them searchable through keyword, vector, and hybrid retrieval. After papers are ingested and indexed, users can ask natural-language questions and receive answers grounded in retrieved paper chunks.

The system is useful as a learning project for production-style RAG architecture: ingestion pipelines, document parsing, embeddings, search indices, LLM orchestration, caching, tracing, containerized services, and Kubernetes deployment assets.

## Features

- arXiv metadata and PDF ingestion with retry/rate-limit handling
- PDF parsing through Docling
- PostgreSQL-backed paper metadata storage
- OpenSearch BM25, vector, and hybrid search
- Jina AI embedding support
- FastAPI endpoints for health checks, search, RAG answers, streaming answers, and agentic answers
- Agentic RAG workflow with guardrails, retrieval, grading, query rewriting, and answer generation
- Optional OpenAI or AWS Bedrock LLM provider
- Optional Redis response caching
- Optional Langfuse and Logfire observability
- Optional Telegram bot and MCP server integrations
- Docker Compose local stack and AWS EKS deployment assets
- Unit, API, integration, and evaluation test folders

## Tech Stack

| Area | Technology |
| --- | --- |
| API | FastAPI, Uvicorn, Pydantic |
| Data ingestion | Apache Airflow, arXiv API, Docling |
| Database | PostgreSQL / SQLAlchemy |
| Search | OpenSearch |
| Embeddings | Jina AI |
| LLM providers | OpenAI, AWS Bedrock |
| Agent workflow | LangGraph-style service nodes |
| Cache | Redis |
| Observability | Langfuse, Logfire |
| UI / clients | Gradio, Telegram bot, MCP tools |
| Dev tooling | uv, pytest, ruff, mypy, Docker |
| Deployment | Docker Compose, GitHub Actions, AWS EKS manifests |

## Setup Instructions

### Prerequisites

- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- Docker Desktop with Docker Compose
- OpenAI API key or AWS Bedrock access
- Jina AI API key
- PostgreSQL database URL
- Redis URL if caching is enabled

### Local Development

```bash
uv sync
cp .env.example .env
```

Edit `.env` and replace the placeholder values with your own credentials. Do not commit `.env`.

Start the local services:

```bash
docker compose up --build -d
```

Open the API docs:

```text
http://localhost:8000/docs
```

Run the API locally without Docker:

```bash
uv run uvicorn src.main:app --reload
```

## Environment Variables

The full template lives in [.env.example](.env.example). Important variables include:

| Variable | Required | Notes |
| --- | --- | --- |
| `PROVIDER` | Yes | `openai` or `bedrock` |
| `OPENAI_API_KEY` | When `PROVIDER=openai` | OpenAI API key |
| `BEDROCK__AWS_REGION` | When `PROVIDER=bedrock` | AWS region for Bedrock |
| `BEDROCK__MODEL_ID` | When `PROVIDER=bedrock` | Bedrock model id |
| `JINA_API_KEY` | Yes | Used for embeddings |
| `POSTGRES_DATABASE_URL` | Yes | PostgreSQL connection string |
| `REDIS__URL` | Yes for cache client | Redis connection string |
| `LANGFUSE__PUBLIC_KEY` | If Langfuse enabled | Langfuse public key |
| `LANGFUSE__SECRET_KEY` | If Langfuse enabled | Langfuse secret key |
| `TELEGRAM__BOT_TOKEN` | If Telegram enabled | Telegram bot token |

Nested settings use double underscores, for example `OPENSEARCH__HOST` and `LANGFUSE__HOST`.

## Usage

Health check:

```bash
curl http://localhost:8000/api/v1/health
```

Hybrid search:

```bash
curl -X POST http://localhost:8000/api/v1/hybrid-search/ \
  -H "Content-Type: application/json" \
  -d '{"query":"transformer attention","top_k":5,"use_hybrid":true}'
```

RAG answer:

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"query":"What problem does attention solve?","top_k":3,"use_hybrid":true}'
```

Agentic answer:

```bash
curl -X POST http://localhost:8000/api/v1/ask-agentic \
  -H "Content-Type: application/json" \
  -d '{"query":"Summarize the main idea behind transformers"}'
```

Run tests:

```bash
uv run pytest
```

Run linting/formatting:

```bash
uv run ruff check .
uv run ruff format .
```

## My Changes

This adapted version keeps the original architecture while adding practical cleanup and safety improvements:

- Rebranded the package metadata and README around the adapted project name `papertrail-rag`.
- Rewrote setup documentation to clearly describe local development, environment variables, usage, attribution, and licensing.
- Replaced realistic-looking API key examples with safer placeholder text.
- Expanded `.gitignore` coverage for local env files, secrets, Docker overrides, generated outputs, local Kubernetes credentials, and key material.
- Added runtime configuration validation for required provider, embedding, database, Redis, Langfuse, and Telegram settings.
- Added early startup failure messages for missing or placeholder credentials.
- Fixed the Telegram worker lock so importing/running the app does not fail on Windows where `fcntl` is unavailable.
- Made the root `secrets.sh` script require an explicit `TARGET_GITHUB_REPO` instead of defaulting to the original upstream repository.
- Added focused tests for runtime configuration validation.

## Credits / Acknowledgements

This project is adapted from:

[https://github.com/sourangshupal/Agentic-RAG-project](https://github.com/sourangshupal/Agentic-RAG-project)

Credit goes to the original project and author for the base Agentic RAG / arXiv paper curation system. This repository is a modified version with documentation, safety, setup, and developer-experience changes layered on top.

## License

This project remains under the MIT License. See [LICENSE](LICENSE).

The original copyright notice is preserved as required by the MIT License:

```text
Copyright (c) 2025 Jam With AI
```

