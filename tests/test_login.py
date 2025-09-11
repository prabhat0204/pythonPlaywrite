import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def login(page, username, password):
    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.click('button[type="submit"]')

def test_successful_login(browser_context):
    page = browser_context
    page.goto('https://example.com/login')
    login(page, 'valid_user', 'valid_password')
    page.wait_for_selector('div.dashboard')  # Wait for the dashboard to load
    assert page.is_visible('div.dashboard')  # Assert that the dashboard is visible

def test_unsuccessful_login(browser_context):
    page = browser_context
    page.goto('https://example.com/login')
    login(page, 'invalid_user', 'invalid_password')
    page.wait_for_selector('div.error-message')  # Wait for the error message to appear
    error_message = page.inner_text('div.error-message')
    assert error_message == 'Invalid username or password.'  # Assert the error message

def test_alert_handling(browser_context):
    page = browser_context
    page.goto('https://example.com/login')
    page.click('button#trigger-alert')  # Example button that triggers an alert
    alert = page.wait_for_event('dialog')
    assert alert.message == 'Expected alert message'
    alert.accept()  # Accept the alert

def test_dropdown_selection(browser_context):
    page = browser_context
    page.goto('https://example.com/login')
    page.select_option('select#user-role', 'admin')  # Select an option from a dropdown
    assert page.input_value('select#user-role') == 'admin'  # Assert the selected value

def test_mouse_hover(browser_context):
    page = browser_context
    page.goto('https://example.com/dashboard')
    page.hover('button#settings')  # Hover over a button
    assert page.is_visible('div#settings-tooltip')  # Assert tooltip visibility

page.wait_for_selector('input[name="username"]')  # Explicit wait for username field

page.fill('xpath=//input[@name="username"]', 'user')  # Using XPath
page.fill('css=input[name="password"]', 'pass')  # Using CSS selector