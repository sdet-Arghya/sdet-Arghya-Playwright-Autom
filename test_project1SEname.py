from playwright.sync_api import sync_playwright

def test_what():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.goto("https://google.com")
            print(page.title())
        finally:
            browser.close()