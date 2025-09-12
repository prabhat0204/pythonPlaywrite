from playwright.sync_api import sync_playwright
from utils.config import BASE_URL, USERNAME, PASSWORD, DROPDOWN_SELECTOR, OPTION_ONE_SELECTOR, ERROR_MESSAGE_INVALID_CREDENTIALS

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.on("dialog", lambda dialog: dialog.accept())
        page.goto(BASE_URL)
        page.click("button#alertButton")
        # Add assertions as needed
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.select_option(DROPDOWN_SELECTOR, OPTION_ONE_SELECTOR)
        # Add assertions as needed
        browser.close()

def test_explicit_wait():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.wait_for_selector("div#someElement", timeout=5000)
        # Add assertions as needed
        browser.close()

def test_multiple_windows():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto(BASE_URL)
        page.click("a#newWindow")
        new_page = context.wait_for_event("page")
        new_page.wait_for_load_state("load")
        # Add assertions as needed
        browser.close()

def test_user_actions():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.hover("div#hoverElement")
        page.click("button#clickButton")
        page.fill("input#textInput", "Sample text")
        # Add assertions as needed
        browser.close()

def test_xpath_locator():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        element = page.locator("xpath=//div[@class='example']")
        assert element.is_visible()
        browser.close()