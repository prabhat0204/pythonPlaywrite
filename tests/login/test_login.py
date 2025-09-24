import pytest
from playwright.sync_api import sync_playwright, Page, expect

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_successful_login(browser):
    page = browser.new_page()
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Welcome", timeout=5000)
    expect(page.locator("text=Welcome")).to_be_visible()
    page.close()

def test_failed_login(browser):
    page = browser.new_page()
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "invalid_user")
    page.fill("input[name='password']", "invalid_password")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Invalid credentials", timeout=5000)
    expect(page.locator("text=Invalid credentials")).to_be_visible()
    page.close()

def test_alert_handling(browser):
    page = browser.new_page()
    page.goto("https://example.com/alert")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#trigger-alert")
    page.wait_for_selector("text=Alert handled", timeout=5000)
    expect(page.locator("text=Alert handled")).to_be_visible()
    page.close()

def test_dropdown_selection(browser):
    page = browser.new_page()
    page.goto("https://example.com/form")
    page.select_option("select#dropdown", "option_value")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Selection successful", timeout=5000)
    expect(page.locator("text=Selection successful")).to_be_visible()
    page.close()

def test_multiple_windows(browser):
    page = browser.new_page()
    page.goto("https://example.com")
    page.click("a[target='_blank']")
    page.wait_for_timeout(1000)  # Wait for the new tab to open
    new_page = page.context.pages[-1]  # Get the last opened page
    expect(new_page.locator("h1")).to_have_text("New Page Title")
    new_page.close()
    page.close()

def test_explicit_wait(browser):
    page = browser.new_page()
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Login successful", timeout=5000)
    expect(page.locator("text=Login successful")).to_be_visible()
    page.close()