"""Tests for XLSX export behavior."""

from pathlib import Path

from openpyxl import load_workbook

from company_scraper.exporter import export_records_to_xlsx
from company_scraper.models import CompanyRecord


def test_export_records_to_xlsx(tmp_path: Path) -> None:
    output_file = tmp_path / "msp2026_urls.xlsx"
    records = [
        CompanyRecord(
            company="Acme",
            category="Elite150",
            website_url="https://acme.com",
            linkedin_url="",
        ),
        CompanyRecord(
            company="Beta",
            category="Pioneer250",
            website_url="https://beta.io",
            linkedin_url="https://linkedin.com/company/beta",
        ),
    ]

    written_path = export_records_to_xlsx(records, output_file, "msp2026")

    assert written_path == output_file
    assert output_file.exists()

    workbook = load_workbook(output_file)
    worksheet = workbook["msp2026"]

    headers = [worksheet.cell(row=1, column=i).value for i in range(1, 5)]
    assert headers == ["Company", "Category", "Website_URL", "LinkedIn_URL"]

    assert worksheet.max_row == 3
    assert worksheet.cell(row=2, column=1).value == "Acme"
    assert worksheet.cell(row=2, column=4).value in (None, "")
    assert worksheet.cell(row=3, column=4).value == "https://linkedin.com/company/beta"