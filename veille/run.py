from __future__ import annotations

import argparse
import logging
from pathlib import Path

from .analyze import build_comparative_note, build_extraction, filter_relevant
from .config import load_config
from .sources import collect_documents
from .summarize import build_report

logging.basicConfig(level=logging.INFO)


def main() -> None:
    parser = argparse.ArgumentParser(description="Veille institutionnelle")
    parser.add_argument("--config", required=True, help="Chemin du fichier config JSON")
    parser.add_argument("--output", required=True, help="Chemin du rapport markdown")
    parser.add_argument(
        "--amended-text",
        help="Texte amendé optionnel (fichier) pour générer un comparatif",
    )
    args = parser.parse_args()

    config = load_config(args.config)
    documents = collect_documents(config)
    extractions = [
        build_extraction(
            document,
            config.detection_keywords,
            config.article_markers,
            config.summary.max_key_articles,
        )
        for document in documents
    ]
    relevant = filter_relevant(extractions)
    relevant = sorted(relevant, key=lambda item: item.relevance_score, reverse=True)
    relevant = relevant[: config.summary.max_items]

    comparative_notes = []
    if args.amended_text:
        amended_text = Path(args.amended_text).read_text(encoding="utf-8")
        for extraction in relevant[:2]:
            comparative_notes.append(build_comparative_note(extraction.document, amended_text))

    report = build_report(relevant, comparative_notes)
    Path(args.output).write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
