from playwright.sync_api import sync_playwright

def test_login_button_css_attributes():
    expected_background_color = 'rgba(0, 123, 255, 1)'  # Example expected value
    expected_font_family = 'Arial, sans-serif'  # Example expected value

    with sync_playwright() as p:
        browser = p.chromium.launch()  # Launching Edge browser
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://example.com/login")  # Navigate to the login page
        
        login_button = page.locator("button#login")  # Locate the login button
        
        # Retrieve CSS properties
        background_color = login_button.evaluate("element => window.getComputedStyle(element).backgroundColor")
        font_family = login_button.evaluate("element => window.getComputedStyle(element).fontFamily")
        
        # Assertions
        assert background_color == expected_background_color, f"Expected background color: {expected_background_color}, but got: {background_color}"
        assert font_family == expected_font_family, f"Expected font family: {expected_font_family}, but got: {font_family}"
        
        context.close()  # Close the context
        browser.close()  # Close the browser

if __name__ == "__main__":
    test_login_button_css_attributes()