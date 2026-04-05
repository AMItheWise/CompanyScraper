"""Fetch and validate CRN dataset payloads."""

from __future__ import annotations

from typing import Any, Mapping

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .config import REQUIRED_SOURCE_KEYS


class FetchError(RuntimeError):
    """Raised when fetching source data fails."""


def build_session(retries: int) -> requests.Session:
    """Build a requests session with retry strategy and browser-like headers."""
    session = requests.Session()
    retry_config = Retry(
        total=retries,
        connect=retries,
        read=retries,
        status=retries,
        backoff_factor=0.5,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET"}),
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry_config)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update(
        {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json,text/plain,*/*",
        }
    )
    return session


def fetch_dataset_payload(data_url: str, timeout: int, retries: int) -> Mapping[str, Any]:
    """Fetch raw JSON payload from the CRN data endpoint."""
    session = build_session(retries)
    try:
        response = session.get(data_url, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise FetchError(f"Failed to fetch dataset from '{data_url}': {exc}") from exc

    try:
        payload = response.json()
    except ValueError as exc:
        raise FetchError(f"Invalid JSON payload from '{data_url}'.") from exc

    if not isinstance(payload, Mapping):
        raise ValueError("Dataset payload must be a JSON object at the top level.")

    return payload


def extract_year_rows(payload: Mapping[str, Any], year: int | str) -> list[Mapping[str, Any]]:
    """Extract and validate rows for a target year."""
    year_key = str(year)
    if year_key not in payload:
        raise ValueError(f"Dataset year '{year_key}' not found in payload.")

    year_blob = payload[year_key]
    if not isinstance(year_blob, Mapping):
        raise ValueError(f"Dataset year '{year_key}' must be a JSON object.")

    raw_rows = year_blob.get("data")
    if not isinstance(raw_rows, list):
        raise ValueError(f"Dataset year '{year_key}' must include a 'data' list.")

    for idx, row in enumerate(raw_rows):
        if not isinstance(row, Mapping):
            raise ValueError(f"Row {idx} in year '{year_key}' is not a JSON object.")
        missing = REQUIRED_SOURCE_KEYS - set(row.keys())
        if missing:
            missing_keys = ", ".join(sorted(missing))
            raise ValueError(
                f"Row {idx} in year '{year_key}' is missing required keys: {missing_keys}."
            )

    return raw_rows


def fetch_year_rows(data_url: str, year: int, timeout: int, retries: int) -> list[Mapping[str, Any]]:
    """Fetch, parse, and validate source rows for the given year."""
    payload = fetch_dataset_payload(data_url=data_url, timeout=timeout, retries=retries)
    return extract_year_rows(payload=payload, year=year)