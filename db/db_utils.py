import os
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime

# Configurazione dalla variabili d’ambiente (definite nel tuo .env)
DB_USER = os.getenv("POSTGRES_USER", "idea")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "idea_pw")
DB_NAME = os.getenv("POSTGRES_DB", "idea_scouter")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

def get_connection():
    """
    Crea una connessione a Postgres e la restituisce.
    """
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

def insert_document(doc: dict):
    """
    Inserisce un documento nella tabella documents.
    I campi mancanti vengono messi a NULL.
    """
    query = """
    INSERT INTO documents (
        source_url, source_name, title, published_at, discovered_at,
        content_type, clean_text, raw_html_path,
        company_name, company_url,
        sector, tech, business_model
    ) VALUES %s
    ON CONFLICT (source_url) DO NOTHING;
    """
    # Prepara i valori (in tuple)
    values = [(
        doc.get("source_url"),
        doc.get("source_name"),
        doc.get("title"),
        doc.get("published_at"),
        doc.get("discovered_at", datetime.utcnow()),
        doc.get("content_type"),
        doc.get("clean_text"),
        doc.get("raw_html_path"),
        doc.get("company_name"),
        doc.get("company_url"),
        doc.get("sector"),
        doc.get("tech"),
        doc.get("business_model"),
    )]

    conn = get_connection()
    cur = conn.cursor()
    execute_values(cur, query, values)
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    # Test veloce con un record finto
    test_doc = {
        "source_url": "https://example.com/article1",
        "source_name": "example_source",
        "title": "My first test article",
        "published_at": datetime.utcnow(),
        "content_type": "news",
        "clean_text": "Questo è un articolo di test...",
        "company_name": "TestStartup",
        "company_url": "https://teststartup.com",
        "sector": ["fintech"],
        "tech": ["AI"],
        "business_model": ["B2B", "SaaS"]
    }

    insert_document(test_doc)
    print("Documento inserito con successo!")
