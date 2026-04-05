"""Project configuration constants."""

from pathlib import Path

DEFAULT_SOURCE_URL = "https://www.crn.com/rankings-and-lists/msp2026"
DEFAULT_DATA_URL = "https://www.crn.com/data-source/msp/msp-data.json"
DEFAULT_TIMEOUT_SECONDS = 30
DEFAULT_RETRIES = 3
DEFAULT_YEAR = 2026
DEFAULT_OUTPUT_PATH = Path("output/msp2026_urls.xlsx")
DEFAULT_SHEET_NAME = "msp2026"

EXPECTED_ROW_COUNT_2026 = 500
EXPECTED_MISSING_LINKEDIN_2026 = 30

SOURCE_WEBSITE_KEY = "URL"
SOURCE_LINKEDIN_KEY = "Linkedin_Link"
SOURCE_COMPANY_KEY = "Company"
SOURCE_CATEGORY_KEY = "Category"

REQUIRED_SOURCE_KEYS = {
    SOURCE_COMPANY_KEY,
    SOURCE_CATEGORY_KEY,
    SOURCE_WEBSITE_KEY,
    SOURCE_LINKEDIN_KEY,
}

OUTPUT_HEADERS = ["Company", "Category", "Website_URL", "LinkedIn_URL"]