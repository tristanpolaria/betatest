from __future__ import annotations

import difflib
import re
from collections import Counter
from typing import Iterable, List

from .models import ComparativeNote, Document, Extraction


def detect_relevance(document: Document, keywords: List[str]) -> float:
    haystack = f"{document.title} {document.summary} {document.raw_text}".lower()
    matches = sum(1 for keyword in keywords if keyword.lower() in haystack)
    return matches / max(len(keywords), 1)


def extract_keywords(document: Document, keywords: List[str]) -> List[str]:
    haystack = f"{document.title} {document.summary} {document.raw_text}".lower()
    return [keyword for keyword in keywords if keyword.lower() in haystack]


def extract_key_articles(text: str, markers: List[str], max_items: int) -> List[str]:
    pattern = r"(?i)\\b(?:" + "|".join(re.escape(marker) for marker in markers) + r")\\s+\\d+\\b"
    matches = re.findall(pattern, text)
    counter = Counter(matches)
    return [item for item, _ in counter.most_common(max_items)]


def extract_amendments(text: str) -> List[str]:
    pattern = r"(?i)amendement\\s+n?\\°?\\s*\\d+"
    return list(dict.fromkeys(re.findall(pattern, text)))


def build_extraction(
    document: Document,
    detection_keywords: List[str],
    article_markers: List[str],
    max_key_articles: int,
) -> Extraction:
    keywords = extract_keywords(document, detection_keywords)
    key_articles = extract_key_articles(document.raw_text, article_markers, max_key_articles)
    amendments = extract_amendments(document.raw_text)
    score = detect_relevance(document, detection_keywords)
    return Extraction(
        document=document,
        keywords=keywords,
        key_articles=key_articles,
        amendments=amendments,
        relevance_score=score,
    )


def build_comparative_note(document: Document, amended_text: str) -> ComparativeNote:
    diff = difflib.unified_diff(
        document.raw_text.splitlines(),
        amended_text.splitlines(),
        lineterm="",
    )
    diff_lines = [line for line in diff if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))]
    before_excerpt = "\n".join(document.raw_text.splitlines()[:8])
    after_excerpt = "\n".join(amended_text.splitlines()[:8])
    changes_summary = "\n".join(diff_lines[:12])
    amendments = extract_amendments(amended_text)
    return ComparativeNote(
        document=document,
        before_excerpt=before_excerpt,
        after_excerpt=after_excerpt,
        changes_summary=changes_summary,
        amendments=amendments,
    )


def filter_relevant(extractions: Iterable[Extraction], threshold: float = 0.15) -> List[Extraction]:
    return [item for item in extractions if item.relevance_score >= threshold]
