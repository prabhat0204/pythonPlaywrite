import pytest
from playwright.sync_api import Page, expect
from utils.constants import *

@pytest.fixture(scope="module")
def setup(page: Page):
    page.goto(BASE_URL)
    yield page

def test_login_with_valid_credentials(setup: Page):
    page = setup
    page.fill("input[name='username']", VALID_USER)
    page.fill("input[name='password']", VALID_PASSWORD)
    page.click(LOGIN_BUTTON_CSS)
    expect(page).to_have_url(EXPECTED_URL_AFTER_LOGIN)

def test_login_with_invalid_credentials(setup: Page):
    page = setup
    page.fill("input[name='username']", INVALID_USER)
    page.fill("input[name='password']", INVALID_PASSWORD)
    page.click(LOGIN_BUTTON_CSS)
    expect(page.locator("text=" + EXPECTED_ERROR_MESSAGE)).to_be_visible()

def test_alert_handling(setup: Page):
    page = setup
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button.trigger-alert")

def test_dropdown_selection(setup: Page):
    page = setup
    page.select_option("select#dropdown", "option_value")
    expect(page.locator("select#dropdown")).to_have_value("option_value")

def test_multiple_windows(setup: Page):
    page = setup
    page.click("a[target='_blank']")
    new_page = page.context.pages[-1]
    expect(new_page).to_have_url("http://example.com/new_page")

def test_user_actions(setup: Page):
    page = setup
    page.hover("button.hover-button")
    page.drag_and_drop("div.source", "div.target")