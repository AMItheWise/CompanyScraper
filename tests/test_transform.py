"""Tests for URL normalization and row transformation."""

from company_scraper.transform import normalize_url, to_company_records


def test_normalize_url_adds_scheme_and_lowercases_host() -> None:
    result = normalize_url("Example.COM/SomePath")
    assert result == "https://example.com/SomePath"


def test_normalize_url_preserves_existing_url_shape() -> None:
    result = normalize_url("https://LinkedIn.com/Company/Foo")
    assert result == "https://linkedin.com/Company/Foo"


def test_transform_keeps_blank_linkedin() -> None:
    rows = [
        {
            "Company": "Acme",
            "Category": "Elite150",
            "URL": "https://acme.com",
            "Linkedin_Link": "   ",
        }
    ]

    records = to_company_records(rows)

    assert len(records) == 1
    assert records[0].linkedin_url == ""


def test_transform_maps_fields() -> None:
    rows = [
        {
            "Company": "Example Co",
            "Category": "Pioneer250",
            "URL": "example.com",
            "Linkedin_Link": "linkedin.com/company/example",
        }
    ]

    records = to_company_records(rows)

    assert records[0].company == "Example Co"
    assert records[0].category == "Pioneer250"
    assert records[0].website_url == "https://example.com"
    assert records[0].linkedin_url == "https://linkedin.com/company/example"


def test_normalize_url_preserves_malformed_non_empty_value() -> None:
    result = normalize_url("https://")
    assert result == "https://"
