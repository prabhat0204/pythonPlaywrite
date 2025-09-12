import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

@pytest.fixture(scope="module")
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

def test_valid_login(page):
    page.goto("https://example.com/login")
    assert page.title() == "Login - Example"

    assert page.locator("input[name='username']").is_visible()
    assert page.locator("input[name='password']").is_visible()
    assert page.locator("button[type='submit']").is_visible()

    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password123")
    page.click("button[type='submit']")

    page.wait_for_url("https://example.com/dashboard")
    assert page.url == "https://example.com/dashboard"