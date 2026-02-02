from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List


@dataclass(frozen=True)
class SourceConfig:
    name: str
    type: str
    url: str
    tags: List[str]


@dataclass(frozen=True)
class SummaryConfig:
    max_items: int
    max_key_articles: int


@dataclass(frozen=True)
class PipelineConfig:
    sources: List[SourceConfig]
    detection_keywords: List[str]
    article_markers: List[str]
    summary: SummaryConfig


def load_config(path: str | Path) -> PipelineConfig:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    sources = [
        SourceConfig(
            name=item["name"],
            type=item["type"],
            url=item["url"],
            tags=item.get("tags", []),
        )
        for item in data.get("sources", [])
    ]
    summary_data: Dict[str, Any] = data.get("summary", {})
    summary = SummaryConfig(
        max_items=summary_data.get("max_items", 20),
        max_key_articles=summary_data.get("max_key_articles", 5),
    )
    return PipelineConfig(
        sources=sources,
        detection_keywords=data.get("detection_keywords", []),
        article_markers=data.get("article_markers", ["Article"]),
        summary=summary,
    )
