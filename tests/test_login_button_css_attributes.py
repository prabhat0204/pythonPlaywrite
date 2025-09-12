import asyncio
from playwright.sync_api import sync_playwright

def test_login_button_css_attributes():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("http://your-application-url.com")  # Replace with your application URL
        
        login_button = page.locator("button#login")  # Adjust the selector as needed
        
        # Retrieve CSS properties
        background_color = login_button.evaluate("element => getComputedStyle(element).backgroundColor")
        font_family = login_button.evaluate("element => getComputedStyle(element).fontFamily")
        
        # Assertions
        assert background_color == "rgba(0, 123, 255, 1)"  # Replace with expected background color
        assert font_family == "'Helvetica Neue', Helvetica, Arial, sans-serif"  # Replace with expected font family
        
        context.close()
        browser.close()

if __name__ == "__main__":
    test_login_button_css_attributes()