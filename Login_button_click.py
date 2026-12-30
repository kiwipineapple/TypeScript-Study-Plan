from playwright.sync_api import sync_playwright

URL = "https://www.condor.com/en-us/"


def main() -> None:
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(URL, timeout=10_000)
            page.get_by_text("Login").click()
            print("Clicked the Login button successfully.")
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    main()