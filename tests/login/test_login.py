import pytest
from playwright.sync_api import Page, expect

def test_login_success(page: Page):
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password123")
    page.click("button[type='submit']")
    expect(page.locator("text=Login successful")).to_be_visible()

def test_login_failure(page: Page):
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "wronguser")
    page.fill("input[name='password']", "wrongpassword")
    page.click("button[type='submit']")
    expect(page.locator("text=Login failed")).to_be_visible()

def test_alert_handling(page: Page):
    page.goto("https://example.com/alert")
    page.click("button#trigger-alert")
    page.on("dialog", lambda dialog: dialog.accept())
    expect(page.locator("text=Alert handled")).to_be_visible()

def test_dropdown_selection(page: Page):
    page.goto("https://example.com/form")
    page.select_option("select#dropdown", "option_value")
    page.click("button[type='submit']")
    expect(page.locator("text=Selection successful")).to_be_visible()

def test_multiple_windows(page: Page):
    page.goto("https://example.com")
    page.click("a[target='_blank']")
    page.wait_for_timeout(1000)  # Wait for the new tab to open
    new_page = page.context.pages[-1]  # Get the last opened page
    expect(new_page.locator("h1")).to_have_text("New Page Title")
    new_page.close()  # Close the new tab

def test_explicit_wait(page: Page):
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password123")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Login successful", timeout=5000)
    expect(page.locator("text=Login successful")).to_be_visible()