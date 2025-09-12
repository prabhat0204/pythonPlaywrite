from playwright.sync_api import sync_playwright

class Config:
    BASE_URL = "https://example.com"
    ERROR_MESSAGE_NOT_FOUND = "The requested resource was not found."
    ERROR_MESSAGE_UNAUTHORIZED = "You are not authorized to access this resource."

def setup_playwright():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    return playwright, browser, context, page

def teardown_playwright(playwright, browser, context):
    context.close()
    browser.close()
    playwright.stop()

if __name__ == "__main__":
    playwright, browser, context, page = setup_playwright()
    
    try:
        page.goto(Config.BASE_URL)
        # Example of handling alerts
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Example of dropdown handling
        page.select_option("select#dropdown", "option_value")
        
        # Example of waiting for an element
        page.wait_for_selector("div#some-element", timeout=5000)
        
        # Example of handling multiple tabs
        page.click("a#open-new-tab")
        context.wait_for_event("page")
        
        # Example of complex user interactions
        page.hover("button#hover-button")
        page.click("button#click-button")
        
    finally:
        teardown_playwright(playwright, browser, context)