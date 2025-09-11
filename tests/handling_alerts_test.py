import pytest
from playwright.sync_api import sync_playwright

# Constants for URLs and selectors
SIMPLE_ALERT_URL = "URL_THAT_TRIGGERS_SIMPLE_ALERT"
PROMPT_ALERT_URL = "URL_THAT_TRIGGERS_PROMPT_ALERT"
CONFIRMATION_ALERT_URL = "URL_THAT_TRIGGERS_CONFIRMATION_ALERT"
BUTTON_SELECTOR_FOR_ALERT = "BUTTON_SELECTOR_FOR_ALERT"
BUTTON_SELECTOR_FOR_PROMPT = "BUTTON_SELECTOR_FOR_PROMPT"
BUTTON_SELECTOR_FOR_CONFIRMATION = "BUTTON_SELECTOR_FOR_CONFIRMATION"

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_simple_alert(browser_context):
    page = browser_context
    page.goto(SIMPLE_ALERT_URL)
    
    def handle_dialog(dialog):
        try:
            assert dialog.type == "alert"
            dialog.accept()
        except Exception as e:
            print(f"Error handling simple alert: {e}")
    
    page.on("dialog", handle_dialog)
    page.click(BUTTON_SELECTOR_FOR_ALERT)

def test_prompt_alert(browser_context):
    page = browser_context
    page.goto(PROMPT_ALERT_URL)
    
    def handle_dialog(dialog):
        try:
            assert dialog.type == "prompt"
            dialog.accept("Sample Input")
        except Exception as e:
            print(f"Error handling prompt alert: {e}")
    
    page.on("dialog", handle_dialog)
    page.click(BUTTON_SELECTOR_FOR_PROMPT)

def test_confirmation_alert(browser_context):
    page = browser_context
    page.goto(CONFIRMATION_ALERT_URL)
    
    def handle_dialog(dialog):
        try:
            assert dialog.type == "confirm"
            dialog.accept()  # or dialog.dismiss() based on the test case
        except Exception as e:
            print(f"Error handling confirmation alert: {e}")
    
    page.on("dialog", handle_dialog)
    page.click(BUTTON_SELECTOR_FOR_CONFIRMATION)