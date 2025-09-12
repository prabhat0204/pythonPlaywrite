import pytest
from playwright.sync_api import Page, expect, sync_playwright
from utils.constants import BASE_URL, VALID_USER, VALID_PASSWORD, EXPECTED_URL_AFTER_LOGIN, EXPECTED_ERROR_MESSAGE

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

@pytest.fixture
def setup(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_login_with_valid_credentials(setup: Page):
    page = setup
    page.goto(BASE_URL)
    page.fill("input[name='username']", VALID_USER)
    page.fill("input[name='password']", VALID_PASSWORD)
    page.click("button[type='submit']")
    expect(page).to_have_url(EXPECTED_URL_AFTER_LOGIN)

def test_login_with_invalid_credentials(setup: Page):
    page = setup
    page.goto(BASE_URL)
    page.fill("input[name='username']", "invalid_user")
    page.fill("input[name='password']", "invalid_password")
    page.click("button[type='submit']")
    error_message = page.locator(".error-message")
    expect(error_message).to_have_text(EXPECTED_ERROR_MESSAGE)

def test_alert_handling(setup: Page):
    page = setup
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button.trigger-alert")

def test_dropdown_selection(setup: Page):
    page = setup
    page.goto(BASE_URL)
    page.select_option("select#dropdown", "option_value")
    expect(page.locator("select#dropdown")).to_have_value("option_value")

def test_multiple_windows(setup: Page):
    page = setup
    page.goto(BASE_URL)
    page.click("a[target='_blank']")
    new_page = page.context.pages[-1]
    expect(new_page).to_have_url("http://example.com/new_page")

def test_user_actions(setup: Page):
    page = setup
    page.goto(BASE_URL)
    page.hover("button.hover-button")
    page.drag_and_drop("div.source", "div.target")