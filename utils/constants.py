import pytest
from playwright.sync_api import Page, expect

LOGIN_URL = "https://example.com/login"
VALID_USERNAME = "user@example.com"
INVALID_USERNAME = "invalid@example.com"
VALID_PASSWORD = "securepassword"
INVALID_PASSWORD = "wrongpassword"
DROPDOWN_SELECTOR = "select#dropdown"

@pytest.fixture(scope="function")
def setup(page: Page):
    yield page
    page.close()

def test_valid_login(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.fill("input#username", VALID_USERNAME)
    page.fill("input#password", VALID_PASSWORD)
    page.click("button#login")
    expect(page).to_have_url("https://example.com/dashboard")

def test_invalid_login(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.fill("input#username", INVALID_USERNAME)
    page.fill("input#password", INVALID_PASSWORD)
    page.click("button#login")
    expect(page.locator("text=Invalid credentials")).to_be_visible()

def test_dropdown_selection(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.select_option(DROPDOWN_SELECTOR, "option_value")
    expect(page.locator(DROPDOWN_SELECTOR)).to_have_value("option_value")

def test_alert_handling(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.click("button#trigger-alert")
    dialog = page.wait_for_event("dialog")
    dialog.accept()
    expect(page.locator("text=Alert accepted")).to_be_visible()

def test_multiple_windows(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.click("a#open-new-window")
    new_page = page.wait_for_event("popup")
    new_page.bring_to_front()
    expect(new_page).to_have_url("https://example.com/new-window")

def test_user_actions(setup: Page):
    page = setup
    page.goto(LOGIN_URL)
    page.hover("button#hover-button")
    page.click("button#click-button")
    page.keyboard.press("Enter")
    expect(page.locator("text=Action completed")).to_be_visible()