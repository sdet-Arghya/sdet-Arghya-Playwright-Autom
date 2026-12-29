from playwright.sync_api import sync_playwright

def test_whom():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.goto("https://www.google.com")
            print(f"Browser name: {browser.browser_type.name}")
        finally:
            browser.close()