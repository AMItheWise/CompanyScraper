"""Tests for payload schema extraction/validation."""

import pytest

from company_scraper.fetcher import extract_year_rows


VALID_PAYLOAD = {
    "2026": {
        "data": [
            {
                "Company": "Acme",
                "Category": "Elite150",
                "URL": "https://acme.com",
                "Linkedin_Link": "https://linkedin.com/company/acme",
            }
        ]
    }
}


def test_extract_year_rows_success() -> None:
    rows = extract_year_rows(VALID_PAYLOAD, 2026)
    assert len(rows) == 1
    assert rows[0]["Company"] == "Acme"


def test_extract_year_rows_missing_year() -> None:
    with pytest.raises(ValueError, match="Dataset year '2025' not found"):
        extract_year_rows(VALID_PAYLOAD, 2025)


def test_extract_year_rows_missing_required_keys() -> None:
    payload = {
        "2026": {
            "data": [
                {
                    "Company": "Acme",
                    "Category": "Elite150",
                    "URL": "https://acme.com",
                }
            ]
        }
    }

    with pytest.raises(ValueError, match="missing required keys: Linkedin_Link"):
        extract_year_rows(payload, 2026)