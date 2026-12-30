from playwright.sync_api import sync_playwright
import re
from pathlib import Path

URL = "https://www.condor.com/en-us/"


def select_calendar_date(page, field_label: str, date_pattern: str) -> None:
    """Open a date field's calendar and select the matching calendar day."""
    page.get_by_label(field_label).click()
    # Condor's calendar exposes its selectable days as buttons. Match the
    # complete accessible name so another month's duplicate day is not chosen.
    page.get_by_role("button", name=re.compile(date_pattern, re.IGNORECASE)).click()


def main() -> None:
    with sync_playwright() as p:
        # Set headless=False if you want to watch the browser while it runs.
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            # page.goto(URL, wait_until="domcontentloaded", timeout=10_000)
            page.goto(URL, timeout=10_000)

            # Fill the flight search form and choose airport suggestions.
            page.get_by_label("Departure from").fill("Frankfurt")
            # page.get_by_text("Frankfurt (FRA)", exact=False).last.click()

            # page.get_by_label("Destination").fill("Tenerife South")
            # page.get_by_text("Tenerife South (TFS)", exact=False).last.click()

            # select_calendar_date(page, "Departure date", r"October\s+30,?\s+2026")
            # select_calendar_date(page, "Return date", r"November\s+5,?\s+2026")

            # page.get_by_role("button", name="Start search").click()
            # page.wait_for_load_state("domcontentloaded")
            # print("Flight search submitted: Frankfurt (FRA) to Tenerife South (TFS), 30 Oct–5 Nov 2026.")

        except Exception as error:
            print(f"Could not check the site: {error}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
