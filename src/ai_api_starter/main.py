"""FastAPI app entrypoint.

Phase 0 surfaces:
  GET /              service banner
  GET /health        binding probe (DB + provider keys)
  GET /v1/version    versioned ping for buyers reading the curl examples

Phase 2+ adds /v1/chat (Claude direct), /v1/rag/ingest, /v1/rag/query.
"""

from __future__ import annotations

from typing import Any

import structlog
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import __version__
from .config import Settings, load_settings


def configure_logging(level: str) -> None:
    structlog.configure(
        processors=[
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso", utc=True),
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(_log_level_value(level)),
    )


def _log_level_value(level: str) -> int:
    levels = {"debug": 10, "info": 20, "warning": 30, "error": 40}
    return levels.get(level.lower(), 20)


def create_app(settings: Settings | None = None) -> FastAPI:
    s = settings or load_settings()
    configure_logging(s.log_level)
    log = structlog.get_logger()

    app = FastAPI(
        title="ai-api-starter",
        version=__version__,
        description=(
            "Production-grade FastAPI template for AI integrations. "
            "Structured output, RAG, multi-LLM routing, observability."
        ),
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["content-type", "authorization", "x-tenant-id"],
    )

    @app.get("/")
    def root() -> dict[str, Any]:
        return {
            "service": "ai-api-starter",
            "version": __version__,
            "phase": 0,
            "docs_url": "/docs",
        }

    @app.get("/health")
    def health() -> dict[str, Any]:
        return {
            "status": "ok",
            "version": __version__,
            "phase": 0,
            "providers": {
                "anthropic": s.anthropic_api_key is not None,
                "openai": s.openai_api_key is not None,
            },
            "database_configured": bool(s.database_url),
        }

    @app.get("/v1/version")
    def v1_version() -> dict[str, Any]:
        return {"version": __version__}

    log.info("ai-api-starter app created", env=s.app_env, port=s.app_port)
    return app


app = create_app()


def run() -> None:
    """Entrypoint exposed via the `ai-api-starter` script in pyproject.toml."""
    s = load_settings()
    uvicorn.run(
        "ai_api_starter.main:app",
        host="0.0.0.0",
        port=s.app_port,
        log_level=s.log_level,
        reload=s.app_env == "development",
    )


if __name__ == "__main__":
    run()
