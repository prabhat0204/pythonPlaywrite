from playwright.sync_api import sync_playwright

def test_basic_login_form():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to the login page
            page.goto("http://example.com/login")

            # Verify the existence of username input field
            username_input = page.locator("input[name='username']")
            assert username_input.count() > 0, "Username input field does not exist"

            # Verify the existence of password input field
            password_input = page.locator("input[name='password']")
            assert password_input.count() > 0, "Password input field does not exist"

            # Verify attributes of username input field
            username_type = username_input.get_attribute("type")
            assert username_type is not None, "Username input type attribute does not exist"
            assert username_type == "text", "Username input type is not text"
            username_placeholder = username_input.get_attribute("placeholder")
            assert username_placeholder is not None, "Username placeholder attribute does not exist"
            assert username_placeholder == "Enter your username", "Username placeholder is incorrect"

            # Verify attributes of password input field
            password_type = password_input.get_attribute("type")
            assert password_type is not None, "Password input type attribute does not exist"
            assert password_type == "password", "Password input type is not password"
            password_placeholder = password_input.get_attribute("placeholder")
            assert password_placeholder is not None, "Password placeholder attribute does not exist"
            assert password_placeholder == "Enter your password", "Password placeholder is incorrect"

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Close the browser context and browser
        context.close()
        browser.close()

if __name__ == "__main__":
    test_basic_login_form()