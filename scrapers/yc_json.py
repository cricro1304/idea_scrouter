import os
import json
import sys
import time
import requests
from datetime import datetime
from dateutil import parser as dtp

YC_JSON_URL = os.getenv("YC_JSON_URL", "https://yc-oss.github.io/api/companies/all.json")

def _safe_dt(val):
    if not val:
        return None
    try:
        return dtp.parse(val)
    except Exception:
        return None
    
def iter_records():
    """
    Yield di record conformi al tuo schema TIER 0-1:
    - content_type: 'portfolio'
    - published_at: None (YC non fornisce sempre una data articolo)
    """
    headers = {"User-Agent": "IdeaScouterBot/0.1 (+contact: you@example.com)"}
    r = requests.get(YC_JSON_URL, headers=headers, timeout=30)
    r.raise_for_status()
    data = r.json()

    # Il formato tipico è {"companies": [ {...}, ... ]} oppure una lista diretta
    companies = data["companies"] if isinstance(data, dict) and "companies" in data else data

    discovered_at = datetime.utcnow()

    for c in companies:
        name = c.get("name") or c.get("slug") or "YC Company"
        website = c.get("website") or c.get("url") or None

        # Descrizione: prova in ordine di ricchezza
        clean_text = (
            c.get("long_description")
            or c.get("one_liner")
            or c.get("description")
            or name
        ) or ""

        # Tag: industries/tags (multi-valore)
        industries = c.get("industries") or c.get("industry") or []
        tags = c.get("tags") or []
        sector = list({*(industries if isinstance(industries, list) else [industries])} - {None, ""}) or None
        tech = list({*(tags if isinstance(tags, list) else [tags])} - {None, ""}) or None

        # Business model non è esplicito → lascia None (lo potrai inferire in seguito)
        business_model = None

        # Costruisci il titolo pagina (coerente col tuo schema)
        title = f"{name} — YC company"

        yield {
            "source_url": YC_JSON_URL,       # proviene dal dump YC
            "source_name": "yc_companies",
            "title": title,
            "published_at": None,            # non è una news, quindi None
            "discovered_at": discovered_at,
            "content_type": "portfolio",
            "clean_text": clean_text,
            "raw_html_path": None,
            "company_name": name,
            "company_url": website,
            "sector": sector,
            "tech": tech,
            "business_model": business_model,
        }
        # rate-limit gentile per non martellare (anche se è GitHub Pages)
        time.sleep(0.002)


if __name__ == "__main__":
    # Piccolo test locale: stampa i primi 3 record come JSON
    for i, rec in enumerate(iter_records()):
        print(json.dumps(rec, default=str)[:300] + "…")
        if i >= 2:
            break