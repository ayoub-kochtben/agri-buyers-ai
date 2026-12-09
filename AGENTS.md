# AGENTS.md — Permanent project rules

## PROJECT

AI platform that finds buyers (importers, wholesalers, distributors)
of agri-food products (dates, apples, tomatoes...) worldwide.

## FIXED STACK (never change without an explicit request from the user)

- **Backend**: Python 3.11 + FastAPI
- **Database**: PostgreSQL + pgvector
- **Deployment**: Docker Compose
- **Frontend (later)**: Next.js + Tailwind
- **AI**: LLM provider configurable through `.env` (`LLM_BASE_URL`, `LLM_API_KEY`,
  `LLM_MODEL`), OpenAI-compatible format. Gemini by default, with a fallback
  provider. No model name or key hard-coded in the code.

## WORKING RULES

1. **One task at a time.** Do only what is asked, nothing else.
2. **Plan before code**: write a short plan (5 lines max) and wait for the user's
   approval if the task touches more than 3 files.
3. **No secrets in the code or in git**: everything goes through `.env`
   (provide a `.env.example` without real values).
4. **Data provenance**: every piece of company data keeps its source,
   its date and a confidence score.
5. **Never make up data**: if a piece of information is missing, use `null`.
6. **Simple code**, commented in French, with tests for important logic.
7. **At the end of each task**, provide: the list of files created or modified,
   the command to run/test, and what remains to be done.
8. **Respect free API quotas**: cache results, pause between
   calls, retry with a wait if a limit is reached.

## TARGET STRUCTURE

```
backend/
frontend/
data/reference/
scripts/
docs/
docker-compose.yml
```
