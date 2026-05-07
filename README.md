# AI API Starter

A public FastAPI template that shows how to wire AI into a production app the way a senior engineer would. Structured output with Pydantic, retrieval-augmented generation over pgvector, multi-LLM routing with automatic fallback, and full observability with cost tracking via Langfuse.

Most cheap "ChatGPT integration" deliverables hand back a single fragile API call with no schema, no retries, and no visibility into what it costs to run. This template is the opposite: every endpoint is typed end to end, every LLM call is traced, every token is attributed to a tenant, and the whole stack runs locally with one command.

## What this is for

Engineering teams who already have an app and want AI features wired in cleanly. Clone the repo, read the code, see exactly how the pieces fit together, then either ship it or hire help to drop it into your own codebase.

## Features

- FastAPI service with typed request and response models
- Pydantic v2 structured output enforcement on every LLM call
- RAG pipeline backed by pgvector with chunking, embedding, retrieval, and citation generation
- Hybrid retrieval (vector plus keyword) with cross-encoder re-ranking for citation quality
- Multi-LLM router that tries Claude first and falls back to OpenAI on rate limits or outages
- Langfuse instrumentation on every call with token counts, latency, cost, and per-tenant attribution
- Docker Compose stack that runs Postgres, pgvector, and Langfuse locally with zero hosted dependencies
- Optional deploy path to Cloudflare Workers or any free-tier Python host

## Phases

- Phase 0: Scaffold FastAPI plus docker-compose for Postgres and Langfuse
- Phase 1: Pydantic schemas for chat, citation, and RAG context with happy and error paths
- Phase 2: Single-LLM `/v1/chat` endpoint with Claude and structured output
- Phase 3: Multi-LLM router with Claude primary and OpenAI fallback
- Phase 4: RAG ingest and query endpoints over pgvector
- Phase 5: Hybrid retrieval and cross-encoder re-ranking
- Phase 6: Langfuse instrumentation with cost tracking and per-tenant attribution
- Phase 7: Architecture diagram and curl examples for every endpoint
- Phase 8: Optional live demo deploy

## Screenshots

![FastAPI docs](screenshots/01-fastapi-docs.png)
![Chat endpoint response](screenshots/02-chat-endpoint.png)
![RAG query with citations](screenshots/03-rag-query.png)
![Langfuse trace view](screenshots/04-langfuse-trace.png)
![Cost dashboard](screenshots/05-cost-dashboard.png)
