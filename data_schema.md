# Campi dati — MVP Idea Scouter (TIER 0–1)

> **Scopo:** elenco dei campi che vogliamo estrarre nelle prime fasi (TIER 0–1). Serve come guida per scraping, normalizzazione e schema DB.

---

## TIER 0 — Must-have (semplici, ad alto ROI)

**Metadati base**

* `source_url` → URL originale della fonte (news, portfolio, press).
* `source_name` → Nome del connettore/fonte (es. `techcrunch_startups`).
* `title` → Titolo della pagina/articolo.
* `published_at` → Data pubblicazione (se disponibile, altrimenti null).
* `discovered_at` → Timestamp di quando il collector ha trovato il documento.
* `content_type` → Tipo (`news`, `press`, `portfolio`, `blog`, `other`).

**Testo pulito**

* `clean_text` → Corpo del testo estratto e normalizzato (per embedding e analisi NLP).
* `raw_html_path` → Path di salvataggio HTML originale (es. S3/MinIO) per audit.

**Identità aziendale minima**

* `company_name` → Nome della startup (se citata o dedotta).
* `company_url` → URL sito ufficiale (se presente).

---

## TIER 1 — Nice-to-have (estrazione con regex/dizionari)

**Tag settore/tecnologia/modello**

* `sector` → Macrosettore (es. `fintech`, `healthtech`, `climate`, `devtools`). Multi-valore.
* `tech` → Tecnologie chiave (es. `LLM`, `CV`, `IoT`, `robotics`). Multi-valore.
* `business_model` → Etichette base (es. `B2B`, `B2C`, `SaaS`, `marketplace`). Multi-valore.

---

## Note operative

* Multi-valore (`sector`, `tech`, `business_model`, `investors`) vanno salvati come array (JSONB in Postgres).

