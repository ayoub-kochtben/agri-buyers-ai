# Agri-Buyers AI

AI platform to find **buyers of agri-food products** (importers, wholesalers, distributors) worldwide: dates, apples, tomatoes…

> **Project status: technical skeleton.** The PostgreSQL + pgvector database and the FastAPI backend start with Docker Compose and expose health routes. Buyer search and the frontend are still to be built.

## Goals

- Search for buying companies by product and by country
- Keep, for every piece of company data, **its source, its date and a confidence score**
- Never make up data: missing information stays `null`
- Use a configurable LLM (OpenAI-compatible format) with a fallback provider

## Stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3.11 + FastAPI |
| Database | PostgreSQL 16 + pgvector |
| Deployment | Docker Compose |
| AI | OpenAI-compatible LLM, configured through `.env` (Gemini by default + fallback) |
| Frontend (coming) | Next.js + Tailwind |

## Structure

```
backend/
├── app/
│   ├── main.py        FastAPI application (routes)
│   └── config.py      Configuration loading (.env)
├── db/init.sql        Enables the pgvector extension on first start
├── Dockerfile
└── requirements.txt
docker-compose.yml     db (pgvector) + backend services
.env.example           Configuration template, without real values
AGENTS.md              Project rules for AI agents
```

Target structure: `backend/`, `frontend/`, `data/reference/`, `scripts/`, `docs/`.

## Quick start

Requirement: [Docker](https://www.docker.com/) with Docker Compose.

1. Copy the example file and fill in the values:

   ```bash
   cp .env.example .env
   ```

2. Start the database and the backend:

   ```bash
   docker compose up --build
   ```

   The backend waits for the database to be ready (healthcheck), then starts on <http://localhost:8000> with auto-reload.

3. Check that everything works:

   ```bash
   curl http://localhost:8000/health      # {"status":"ok"}
   curl http://localhost:8000/health/db   # {"db":"ok","pgvector":true}
   ```

Interactive API documentation is available at <http://localhost:8000/docs>.

## Configuration (`.env`)

| Variable | Purpose |
| --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | PostgreSQL database credentials |
| `DATABASE_URL` | Connection URL, e.g. `postgresql://user:password@db:5432/mydb` |
| `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` | Main LLM provider |
| `LLM_FALLBACK_BASE_URL`, `LLM_FALLBACK_API_KEY`, `LLM_FALLBACK_MODEL` | Fallback LLM provider |

No secret is versioned: the `.env` file is ignored by Git.

## Roadmap

- [x] Skeleton: Docker Compose, FastAPI, PostgreSQL + pgvector
- [ ] Company data model (source, date, confidence score)
- [ ] Buyer collection and search by product and by country
- [ ] LLM integration (main + fallback, caching and quota handling)
- [ ] Next.js + Tailwind frontend

## Project rules

The working rules (one task at a time, no secrets in Git, data provenance, code commented in French, tests for important logic) are described in [AGENTS.md](AGENTS.md).
