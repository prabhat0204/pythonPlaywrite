from playwright.sync_api import sync_playwright

def setup_browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    return context, browser

def test_login_flow():
    context, browser = setup_browser()
    page = context.new_page()
    
    try:
        page.goto("https://example.com/login")
        
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button#submit")
        
        page.wait_for_selector("text=Welcome")
        assert page.is_visible("text=Welcome")
        
        # Handling alerts
        def handle_dialog(dialog):
            print(dialog.message)
            dialog.accept()
        
        page.on("dialog", handle_dialog)
        
        # Example of handling a dropdown
        page.select_option("select#dropdown", "option_value")
        
    finally:
        context.close()
        browser.close()

if __name__ == "__main__":
    test_login_flow()