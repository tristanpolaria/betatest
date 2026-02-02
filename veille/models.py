from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class Document:
    source: str
    title: str
    url: str
    published_at: datetime | None
    summary: str
    raw_text: str
    tags: List[str] = field(default_factory=list)


@dataclass
class Extraction:
    document: Document
    keywords: List[str]
    key_articles: List[str]
    amendments: List[str]
    relevance_score: float


@dataclass
class ComparativeNote:
    document: Document
    before_excerpt: str
    after_excerpt: str
    changes_summary: str
    amendments: List[str]
