from playwright.sync_api import sync_playwright
import pytest

def test_login_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com/login")

        # Test title
        assert page.title() == "Login Page"

        # Test username field attributes
        username_input = page.locator("input[name='username']")
        assert username_input.is_visible()
        assert username_input.get_attribute("placeholder") == "Enter your username"
        assert username_input.get_attribute("type") == "text"

        # Test password field attributes
        password_input = page.locator("input[name='password']")
        assert password_input.is_visible()
        assert password_input.get_attribute("placeholder") == "Enter your password"
        assert password_input.get_attribute("type") == "password"

        # Test login button CSS
        login_button = page.locator("button[type='submit']")
        assert login_button.is_visible()
        assert login_button.evaluate("el => window.getComputedStyle(el).backgroundColor") == "rgb(0, 123, 255)"  # Example RGB value

        # Test valid login
        page.fill("input[name='username']", "validUser")
        page.fill("input[name='password']", "validPassword")
        page.click("button[type='submit']")
        assert page.url == "http://example.com/dashboard"

        # Test invalid login
        page.fill("input[name='username']", "invalidUser")
        page.fill("input[name='password']", "invalidPassword")
        page.click("button[type='submit']")
        assert page.locator(".error-message").is_visible()
        assert page.locator(".error-message").text_content() == "Invalid username or password."

        context.close()
        browser.close()