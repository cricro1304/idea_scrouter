-- 001_create_extension_and_tables.sql
-- Schema minimo per Idea Scouter (TIER 0–1)

-- Estensione per UUID (per gen_random_uuid)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Tabella principale: documents
CREATE TABLE IF NOT EXISTS documents (
  id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),

  -- Metadati base
  source_url       TEXT        NOT NULL,
  source_name      TEXT        NOT NULL,
  title            TEXT,
  published_at     TIMESTAMPTZ,
  discovered_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  content_type     TEXT        NOT NULL
                  CHECK (content_type IN ('news','press','portfolio','blog','other')),

  -- Testo pulito
  clean_text       TEXT        NOT NULL,
  raw_html_path    TEXT,

  -- Identità aziendale minima
  company_name     TEXT,
  company_url      TEXT,

  -- TIER 1 — Tag settore/tecnologia/modello (multi-valore)
  sector           TEXT[],     -- es. {'fintech','healthtech'}
  tech             TEXT[],     -- es. {'LLM','CV','IoT'}
  business_model   TEXT[]      -- es. {'B2B','SaaS','marketplace'}
);

-- Indici utili
CREATE INDEX IF NOT EXISTS ix_documents_published_at   ON documents (published_at DESC);
CREATE INDEX IF NOT EXISTS ix_documents_discovered_at  ON documents (discovered_at DESC);
CREATE INDEX IF NOT EXISTS ix_documents_source_name    ON documents (source_name);
CREATE INDEX IF NOT EXISTS ix_documents_content_type   ON documents (content_type);

-- Indici GIN per array (settori/tech/modelli)
CREATE INDEX IF NOT EXISTS ix_documents_sector_gin         ON documents USING GIN (sector);
CREATE INDEX IF NOT EXISTS ix_documents_tech_gin           ON documents USING GIN (tech);
CREATE INDEX IF NOT EXISTS ix_documents_business_model_gin ON documents USING GIN (business_model);

-- (Facoltativo) per ricerche case-insensitive su company_name
CREATE INDEX IF NOT EXISTS ix_documents_company_name_lower ON documents (LOWER(company_name));

-- (Facoltativo) per evitare duplicati esatti sulla stessa fonte/URL
CREATE UNIQUE INDEX IF NOT EXISTS ux_documents_sourceurl ON documents (source_url);
