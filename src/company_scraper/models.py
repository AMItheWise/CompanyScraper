"""Typed data models for scraper output."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CompanyRecord:
    """Normalized output row."""

    company: str
    category: str
    website_url: str
    linkedin_url: str