from __future__ import annotations

from datetime import datetime
from typing import Iterable, List

from .models import ComparativeNote, Extraction


def format_extraction(extraction: Extraction) -> str:
    document = extraction.document
    published = document.published_at.isoformat() if document.published_at else "n/a"
    keywords = ", ".join(extraction.keywords) or "-"
    key_articles = ", ".join(extraction.key_articles) or "-"
    amendments = ", ".join(extraction.amendments) or "-"
    return (
        f"### {document.title}\n"
        f"- Source: {document.source}\n"
        f"- Date: {published}\n"
        f"- URL: {document.url}\n"
        f"- Pertinence: {extraction.relevance_score:.2f}\n"
        f"- Mots-clés: {keywords}\n"
        f"- Articles clés: {key_articles}\n"
        f"- Amendements détectés: {amendments}\n"
        f"- Résumé: {document.summary or 'n/a'}\n"
    )


def format_comparative(note: ComparativeNote) -> str:
    return (
        f"### Comparatif: {note.document.title}\n"
        f"- Amendements: {', '.join(note.amendments) or '-'}\n"
        "\n"
        "**Extrait avant**\n"
        f"```
{note.before_excerpt}
```\n"
        "**Extrait après**\n"
        f"```
{note.after_excerpt}
```\n"
        "**Synthèse des changements**\n"
        f"```
{note.changes_summary}
```\n"
    )


def build_report(
    extractions: Iterable[Extraction],
    comparative_notes: List[ComparativeNote],
) -> str:
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# Note de veille", "", f"Générée le {timestamp}.", ""]
    for extraction in extractions:
        lines.append(format_extraction(extraction))
    if comparative_notes:
        lines.append("## Comparatifs avant / après")
        for note in comparative_notes:
            lines.append(format_comparative(note))
    return "\n".join(lines)
