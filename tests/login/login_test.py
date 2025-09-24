from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    return context, browser

def test_login_flow():
    context, browser = setup_browser()
    page = context.new_page()
    
    # Navigate to the login page
    page.goto("https://example.com/login")
    
    # Input user credentials
    page.fill("input[name='username']", "your_username")
    page.fill("input[name='password']", "your_password")
    
    # Handle potential alerts
    page.on("dialog", lambda dialog: dialog.accept())
    
    # Click the submit button
    page.click("button#submit")
    
    # Wait for the welcome message to appear
    page.wait_for_selector("text=Welcome")
    assert page.is_visible("text=Welcome")
    
    # Example of handling a dropdown (if applicable)
    # page.select_option("select#dropdown", "option_value")
    
    # Example of handling multiple tabs (if applicable)
    # new_page = context.new_page()
    # new_page.goto("https://example.com/another_page")
    
    # Close the context and browser
    context.close()
    browser.close()

if __name__ == "__main__":
    test_login_flow()