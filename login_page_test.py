from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.set_viewport_size({"width": 1280, "height": 720})
        page.goto("https://www.saucedemo.com")

        try:
            test_title(page)
            test_login_form_attributes(page)
            test_login_button_css_attributes(page)
            test_valid_login(page)
            test_invalid_login(page)
        finally:
            context.close()
            browser.close()

def test_title(page):
    expected_title = "Swag Labs"
    actual_title = page.title()
    assert actual_title == expected_title, f"Expected title '{expected_title}', but got '{actual_title}'"

def test_login_form_attributes(page):
    username_input = page.locator("input[data-test='username']")
    password_input = page.locator("input[data-test='password']")
    login_button = page.locator("input[data-test='login-button']")

    assert username_input.is_visible(), "Username input field is missing"
    assert username_input.get_attribute("placeholder") == "Username", "Username placeholder is incorrect"
    assert password_input.is_visible(), "Password input field is missing"
    assert password_input.get_attribute("placeholder") == "Password", "Password placeholder is incorrect"
    assert login_button.is_visible(), "Login button is missing"

def test_login_button_css_attributes(page):
    login_button = page.locator("input[data-test='login-button']")
    assert login_button.evaluate("element => getComputedStyle(element).backgroundColor") == "rgba(255, 0, 0, 1)", "Login button background color is incorrect"
    assert login_button.evaluate("element => getComputedStyle(element).color") == "rgba(255, 255, 255, 1)", "Login button text color is incorrect"

def test_valid_login(page):
    page.fill("input[data-test='username']", "standard_user")
    page.fill("input[data-test='password']", "secret_sauce")
    page.click("input[data-test='login-button']")
    page.wait_for_url("https://www.saucedemo.com/inventory.html")
    assert page.url == "https://www.saucedemo.com/inventory.html", "Login failed, URL did not match"

def test_invalid_login(page):
    page.fill("input[data-test='username']", "invalid_user")
    page.fill("input[data-test='password']", "wrong_password")
    page.click("input[data-test='login-button']")
    error_message = page.locator("h3[data-test='error']")
    assert error_message.is_visible(), "Error message is missing"
    assert error_message.inner_text() == "Epic sadface: Username and password do not match any user in this service", "Error message is incorrect"

if __name__ == "__main__":
    run_tests()