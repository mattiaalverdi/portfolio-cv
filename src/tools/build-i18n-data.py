"""Rigenera src/i18n-data.js dai due JSON di contenuto (fallback per file:// dove fetch è bloccato).

Uso: python src/tools/build-i18n-data.py
"""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
CONTENT = SRC / "source" / "content"
OUT = SRC / "i18n-data.js"


def carica(nome):
    return json.loads((CONTENT / nome).read_text(encoding="utf-8"))


dati = {"en": carica("content.json"), "it": carica("content.it.json")}
corpo = json.dumps(dati, ensure_ascii=False, separators=(",", ":"))
OUT.write_text(
    "// Generato da tools/build-i18n-data.py: non modificare a mano.\n"
    f"window.__I18N__={corpo};\n",
    encoding="utf-8",
)
print(f"Scritto {OUT} ({OUT.stat().st_size} byte)")
