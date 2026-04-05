"""Transform source rows into normalized records."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from urllib.parse import urlsplit, urlunsplit

from .config import (
    SOURCE_CATEGORY_KEY,
    SOURCE_COMPANY_KEY,
    SOURCE_LINKEDIN_KEY,
    SOURCE_WEBSITE_KEY,
)
from .models import CompanyRecord


def _normalize_netloc(parts_netloc: str, hostname: str | None, port: int | None) -> str:
    user_info = ""
    host = hostname or ""

    if host and ":" in host and not host.startswith("["):
        host = f"[{host}]"
    host = host.lower()

    if "@" in parts_netloc:
        user_info = parts_netloc.split("@", maxsplit=1)[0] + "@"

    port_suffix = f":{port}" if port else ""
    return f"{user_info}{host}{port_suffix}"


def normalize_url(raw_url: str, allow_blank: bool = False) -> str:
    """Normalize URL with trimmed text, default scheme, and lowercase scheme+host only."""
    value = raw_url.strip()
    if not value:
        return "" if allow_blank else ""

    if "://" not in value:
        value = f"https://{value}"

    split = urlsplit(value)
    if not split.netloc and split.path:
        # Defensive fallback for malformed values that still look like domains.
        value = f"https://{split.path}"
        split = urlsplit(value)

    if not split.netloc:
        # Keep malformed non-empty source values instead of failing the whole export.
        return value

    normalized_netloc = _normalize_netloc(split.netloc, split.hostname, split.port)
    return urlunsplit((split.scheme.lower(), normalized_netloc, split.path, split.query, split.fragment))


def to_company_records(rows: Iterable[Mapping[str, object]]) -> list[CompanyRecord]:
    """Convert source rows to normalized company records."""
    records: list[CompanyRecord] = []
    for row in rows:
        company = str(row.get(SOURCE_COMPANY_KEY, "")).strip()
        category = str(row.get(SOURCE_CATEGORY_KEY, "")).strip()
        website_raw = str(row.get(SOURCE_WEBSITE_KEY, "")).strip()
        linkedin_raw = str(row.get(SOURCE_LINKEDIN_KEY, "")).strip()

        website_url = normalize_url(website_raw, allow_blank=False)
        linkedin_url = normalize_url(linkedin_raw, allow_blank=True) if linkedin_raw else ""

        records.append(
            CompanyRecord(
                company=company,
                category=category,
                website_url=website_url,
                linkedin_url=linkedin_url,
            )
        )

    return records
