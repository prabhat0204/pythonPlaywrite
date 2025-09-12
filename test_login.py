from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

    try:
        # Test: Validate the web page title
        page.goto("https://example.com/login")
        assert page.title() == "Login - Example", "Page title does not match."

        # Test: Check the placeholder attribute of the username input field
        username_input = page.locator("input[name='username']")
        assert username_input.get_attribute("placeholder") == "Enter your username", "Username placeholder does not match."

        # Test: Retrieve the CSS properties of the login button
        login_button = page.locator("button[type='submit']")
        css_properties = login_button.evaluate("element => window.getComputedStyle(element)")
        assert css_properties['backgroundColor'] == "rgb(0, 123, 255)", "Login button background color does not match."

        # Test: Successful login scenario
        username_input.fill("valid_user")
        password_input = page.locator("input[name='password']")
        if password_input.is_visible():
            password_input.fill("valid_password")
        else:
            raise Exception("Password input field is not visible.")
        login_button.click()
        assert page.url == "https://example.com/dashboard", "Login was not successful."

        # Test: Failed login scenario
        page.goto("https://example.com/login")  # Navigate back to login
        username_input.fill("invalid_user")
        password_input.fill("invalid_password")
        login_button.click()
        assert page.locator(".error-message").is_visible(), "Error message is not visible."
        assert page.locator(".error-message").inner_text() == "Invalid username or password.", "Error message text does not match."

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)