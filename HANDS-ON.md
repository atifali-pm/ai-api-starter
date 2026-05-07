# HANDS-ON: AI API Starter

This is the kickoff guide for the next Claude session. Read it top to bottom before writing any feature code.

## Screenshots

When you hit a UI milestone (FastAPI docs page rendering, a successful chat call, a RAG query returning citations, a Langfuse trace, the cost dashboard), capture a screenshot and save it to `/screenshots/` at the repo root. Use descriptive filenames like `01-fastapi-docs.png`, `02-chat-endpoint.png`, `03-rag-query.png`, `04-langfuse-trace.png`, `05-cost-dashboard.png`.

**Embed every screenshot in README.md** via relative markdown image refs: `![Dashboard](screenshots/04-langfuse-trace.png)`. A public repo with screenshots embedded in the README is a complete portfolio artifact. **A live deploy URL is optional, not required.** Most viewers who land on the GitHub page see the app in action through the README; that IS the demo.

`/screenshots/` is the one canonical location for source image files. Do not duplicate them into `/docs/` or `/public/`. The README and the portfolio site both reference them from `/screenshots/` (the portfolio-maintainer copies them to the site's public dir at promotion time).

The portfolio-maintainer at `~/projects/portfolio/.claude/agents/portfolio-maintainer.md` looks in `/screenshots/` when deciding whether to promote the project to atifali.pages.dev. No screenshots = the project does not qualify.

## Preflight

- Docker Desktop or Docker Engine running
- Docker Compose v2
- Python 3.11 or newer (for local dev outside the container)
- Free ports: 8000 (FastAPI), 5432 (Postgres), 3000 (Langfuse)
- API keys ready: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`
- A `.env` file based on `.env.example` (Phase 0 will create it)

## Kickoff prompt

Paste this into a fresh Claude session in `/home/atif/projects/ai-api-starter/`:

```
You are continuing the AI API Starter build. Read these in order before writing anything:

1. /home/atif/projects/ai-api-starter/HANDS-ON.md
2. /home/atif/.claude/projects/-home-atif-projects-ai-api-starter/memory/MEMORY.md and every file it indexes
3. /home/atif/.claude/projects/-home-atif-projects-portfolio/memory/project_ai_api_starter.md (the source idea spec)

Then start Phase 0: scaffold the FastAPI app, docker-compose with Postgres+pgvector and Langfuse, .env.example, project layout. Confirm the plan with me before installing dependencies. Save screenshots to /screenshots/ at every visible milestone and embed them in README.md.
```

## Phase plan

- [x] Phase 0 DONE 2026-05-07. FastAPI app at `src/ai_api_starter/main.py` with `/`, `/health`, `/v1/version`. Pydantic-settings config in `config.py`. docker-compose boots Postgres 16 + pgvector 0.8.2 + auto-applied schema (`tenants` table seeded with the `local` dev tenant). Langfuse v2 deferred to Phase 6 (commented block in compose file). Lint clean (ruff), boot verified end-to-end with curl against `/health` returning provider-key + DB-config flags.
- [ ] Phase 1: Pydantic v2 schemas (`ChatRequest`, `ChatResponse`, `Citation`, `RAGContext`); validation tests for happy and error paths
- [ ] Phase 2: `/v1/chat` endpoint with Claude integration; structured output enforced via Pydantic; typed response
- [ ] Phase 3: Multi-LLM router in `routes/llm.py`; Claude primary, OpenAI fallback on rate limit or outage; provider used logged in response
- [ ] Phase 4: RAG ingest and query (`/v1/rag/ingest`, `/v1/rag/query`); chunking, embedding, retrieval, citation generation
- [ ] Phase 5: Hybrid retrieval (vector + keyword) + cross-encoder re-rank
- [ ] Phase 6: Langfuse instrumentation on every LLM call; token counts, latency, cost, per-tenant attribution via header
- [ ] Phase 7: README architecture diagram + curl examples for every endpoint
- [ ] Phase 8 (optional): Live demo deploy on Cloudflare Workers, Railway, or Render free tier

## Known gotchas

- Anthropic and OpenAI SDKs have different streaming protocols. Abstract behind a common interface in the router.
- pgvector requires the `vector` extension. Add it via the Postgres init script in docker-compose, not at runtime.
- Langfuse self-hosted needs initial admin setup on first run. Document the bootstrap flow in the README.
- Fallback logic must distinguish rate-limit errors (retry on alternate provider) from schema errors (do not retry, fail loudly with the validation error).
- Pydantic v2 syntax differs from v1. Pin `pydantic>=2.0` and use `model_validate`, not `parse_obj`.
- Cost tracking via Langfuse needs the `usage` field on the response. Not every model returns it consistently. Check both providers and normalize.
- The `vector` column type in pgvector needs an explicit dimension. Pick once based on the embedding model and stick with it. Mixing dimensions in one table will not work.
