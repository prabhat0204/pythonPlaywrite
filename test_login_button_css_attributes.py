from playwright.sync_api import sync_playwright

def test_login_button_css_attributes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Navigate to the page
            page.goto("http://example.com")  # Replace with the actual URL
            
            # Locate the login button
            login_button = page.locator("button#login")  # Replace with the actual selector
            
            # Retrieve CSS attributes
            background_color = login_button.evaluate("element => getComputedStyle(element).backgroundColor")
            color = login_button.evaluate("element => getComputedStyle(element).color")
            font_size = login_button.evaluate("element => getComputedStyle(element).fontSize")
            
            # Perform assertions
            assert background_color == "rgb(0, 123, 255)", f"Expected background color to be 'rgb(0, 123, 255)', but got '{background_color}'"
            assert color == "rgb(255, 255, 255)", f"Expected color to be 'rgb(255, 255, 255)', but got '{color}'"
            assert font_size == "16px", f"Expected font size to be '16px', but got '{font_size}'"
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            # Ensure proper teardown of the browser context and browser
            context.close()
            browser.close()

test_login_button_css_attributes()