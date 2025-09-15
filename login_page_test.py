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
            test_basic_login_form(page)
            test_login_button_css_attributes(page)
            test_valid_login(page)
            test_invalid_login(page)
        finally:
            context.close()
            browser.close()

def test_title(page):
    assert page.title() == "Swag Labs"

def test_basic_login_form(page):
    username_input = page.locator("input[data-test='username']")
    password_input = page.locator("input[data-test='password']")
    login_button = page.locator("input[data-test='login-button']")

    assert username_input.is_visible()
    assert username_input.get_attribute("placeholder") == "Username"
    assert username_input.get_attribute("type") == "text"

    assert password_input.is_visible()
    assert password_input.get_attribute("placeholder") == "Password"
    assert password_input.get_attribute("type") == "password"

    assert login_button.is_visible()

def test_login_button_css_attributes(page):
    login_button = page.locator("input[data-test='login-button']")
    assert login_button.evaluate("element => getComputedStyle(element).backgroundColor") == "rgba(255, 0, 0, 1)"
    assert login_button.evaluate("element => getComputedStyle(element).color") == "rgba(255, 255, 255, 1)"

def test_valid_login(page):
    page.fill("input[data-test='username']", "standard_user")
    page.fill("input[data-test='password']", "secret_sauce")
    page.click("input[data-test='login-button']")
    page.wait_for_url("https://www.saucedemo.com/inventory.html")
    assert page.url == "https://www.saucedemo.com/inventory.html"

def test_invalid_login(page):
    page.fill("input[data-test='username']", "invalid_user")
    page.fill("input[data-test='password']", "wrong_password")
    page.click("input[data-test='login-button']")
    error_message = page.locator("h3[data-test='error']")
    assert error_message.is_visible()
    assert error_message.inner_text() == "Epic sadface: Username and password do not match any user in this service"

if __name__ == "__main__":
    run_tests()