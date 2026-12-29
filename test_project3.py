import re
from playwright.sync_api import expect

def test_google_search(page):
    page.wait_for_timeout(5000)
    page.goto("https://www.google.com/ncr")
    try:
        page.get_by_role("button", name="Accept all").click(timeout=5000)
    except:
        print('No popup found')
    page.wait_for_timeout(5000)
    try:
        
        page.get_by_role("checkbox", name="I am not a robot").click(timeout=5000)
    except:
        print('No captcha found')
    page.wait_for_timeout(5000)
    page.get_by_role("Combobox", name="Search").fill("Playwright python")
    page.keyboard.press("Enter")
    #page.wait_for_load_state("networkidle")
    page.wait_for_timeout(5000)
    expect(page).to_have_title(re.compile("Playwright", re.IGNORECASE))