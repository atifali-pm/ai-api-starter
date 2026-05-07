-- Enable pgvector for the application database. Used by the RAG pipeline
-- in Phase 4 for vector similarity search over chunked source content.
CREATE EXTENSION IF NOT EXISTS vector;

-- Tenant scoping. Phase 6 will add header-based per-tenant attribution
-- on every LLM call; the schema is in place from Phase 0 so migrations
-- never need to backfill tenant ids.
CREATE TABLE IF NOT EXISTS tenants (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  slug TEXT UNIQUE NOT NULL,
  display_name TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Seed a single dev tenant so local testing never has to think about it.
INSERT INTO tenants (slug, display_name)
VALUES ('local', 'Local Development')
ON CONFLICT (slug) DO NOTHING;
