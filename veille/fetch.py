from __future__ import annotations

import logging
import urllib.request
from typing import Optional

LOGGER = logging.getLogger(__name__)


def fetch_url(url: str, timeout: int = 20) -> str:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "veille-institutionnelle/1.0"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def safe_fetch(url: str, timeout: int = 20) -> Optional[str]:
    try:
        return fetch_url(url, timeout=timeout)
    except Exception as exc:  # pragma: no cover - logging only
        LOGGER.warning("Impossible de récupérer %s: %s", url, exc)
        return None
