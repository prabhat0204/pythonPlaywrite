import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def setup_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com/login")  # Replace with actual login URL
        yield page
        context.close()
        browser.close()

def test_page_title(setup_browser):
    page = setup_browser
    assert page.title() == "Expected Title"  # Replace with actual expected title

def test_login_form_attributes(setup_browser):
    page = setup_browser
    assert page.locator("input[name='username']").is_visible()
    assert page.locator("input[name='password']").is_visible()

def test_css_properties_of_login_button(setup_browser):
    page = setup_browser
    button = page.locator("button[type='submit']")
    assert button.evaluate("el => getComputedStyle(el).backgroundColor") == "expectedColor"  # Replace with actual expected color

def test_valid_login(setup_browser):
    page = setup_browser
    page.fill("input[name='username']", "validUser")  # Replace with actual valid username
    page.fill("input[name='password']", "validPassword")  # Replace with actual valid password
    page.click("button[type='submit']")
    assert page.url == "http://example.com/dashboard"  # Replace with actual expected URL after login

def test_invalid_login(setup_browser):
    page = setup_browser
    page.fill("input[name='username']", "invalidUser")  # Replace with actual invalid username
    page.fill("input[name='password']", "invalidPassword")  # Replace with actual invalid password
    page.click("button[type='submit']")
    assert page.locator("text='Invalid credentials'").is_visible()  # Replace with actual error message

def test_alert_handling(setup_browser):
    page = setup_browser
    page.fill("input[name='username']", "validUser")
    page.fill("input[name='password']", "validPassword")
    page.click("button[type='submit']")
    page.wait_for_timeout(1000)  # Wait for alert to appear
    alert = page.locator("text='Welcome!'")  # Replace with actual alert text
    assert alert.is_visible()

def test_dropdown_functionality(setup_browser):
    page = setup_browser
    page.select_option("select[name='options']", "optionValue")  # Replace with actual dropdown name and value
    assert page.locator("select[name='options']").input_value() == "optionValue"

def test_switching_windows(setup_browser):
    page = setup_browser
    page.click("a[target='_blank']")  # Replace with actual link that opens a new tab
    page.wait_for_timeout(1000)  # Wait for new tab to open
    page.context.pages[1].bring_to_front()  # Switch to the new tab
    assert page.title() == "New Tab Title"  # Replace with actual expected title of the new tab

def test_mouse_hover(setup_browser):
    page = setup_browser
    page.hover("button#hoverButton")  # Replace with actual button selector
    assert page.locator("text='Hovered!'").is_visible()  # Replace with actual text that appears on hover

def test_drag_and_drop(setup_browser):
    page = setup_browser
    source = page.locator("#dragSource")  # Replace with actual source element
    target = page.locator("#dropTarget")  # Replace with actual target element
    source.drag_to(target)
    assert target.locator("text='Dropped!'").is_visible()  # Replace with actual text that appears after drop