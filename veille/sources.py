from __future__ import annotations

import logging
from typing import List

from .config import PipelineConfig
from .fetch import safe_fetch
from .models import Document
from .parse import parse_rss

LOGGER = logging.getLogger(__name__)


def collect_documents(config: PipelineConfig) -> List[Document]:
    documents: List[Document] = []
    for source in config.sources:
        if source.type != "rss":
            LOGGER.warning("Type de source non supporté: %s", source.type)
            continue
        payload = safe_fetch(source.url)
        if not payload:
            continue
        try:
            documents.extend(parse_rss(payload, source.name, source.tags))
        except Exception as exc:  # pragma: no cover
            LOGGER.warning("Erreur parsing %s: %s", source.name, exc)
    return documents
