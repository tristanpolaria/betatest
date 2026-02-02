from __future__ import annotations

import html
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
from typing import List

from .models import Document


def _parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return parsedate_to_datetime(value)
    except Exception:
        return None


def parse_rss(xml_text: str, source: str, tags: List[str]) -> List[Document]:
    root = ET.fromstring(xml_text)
    items = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        description = html.unescape(item.findtext("description") or "").strip()
        pub_date = _parse_date(item.findtext("pubDate"))
        items.append(
            Document(
                source=source,
                title=title,
                url=link,
                published_at=pub_date,
                summary=description,
                raw_text=strip_html(description),
                tags=tags,
            )
        )
    return items


def strip_html(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()
