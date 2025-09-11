import pytest
from playwright.sync_api import Page, expect

class TestLoginPage:
    @pytest.fixture(scope="function")
    def setup(self, browser):
        self.page = browser.new_page()
        yield
        self.page.close()

    def test_login_form_attributes(self, setup):
        # Navigate to the login page
        self.page.goto("https://example.com/login")

        # Verify username field attributes
        username_field = self.page.locator("#username")
        expect(username_field).to_be_visible()
        expect(username_field.get_attribute("placeholder")).to_equal("Enter your username")

        # Verify password field attributes
        password_field = self.page.locator("#password")
        expect(password_field).to_be_visible()
        expect(password_field.get_attribute("placeholder")).to_equal("Enter your password")

        # Verify login button visibility
        login_button = self.page.locator("#login-button")
        expect(login_button).to_be_visible()

    def test_successful_login(self, setup):
        # Navigate to the login page
        self.page.goto("https://example.com/login")

        # Fill in the username and password
        self.page.fill("#username", "testuser")
        self.page.fill("#password", "password123")

        # Click the login button
        self.page.click("#login-button")

        # Validate successful login
        expect(self.page).to_have_url("https://example.com/dashboard")
        expect(self.page.locator("#welcome-message")).to_be_visible()

    def test_alert_handling(self, setup):
        # Navigate to the login page
        self.page.goto("https://example.com/login")

        # Trigger an alert (this is an example; adjust based on actual implementation)
        self.page.click("#trigger-alert")

        # Handle the alert
        self.page.on("dialog", lambda dialog: dialog.accept())

    def test_dropdown_selection(self, setup):
        # Navigate to the login page
        self.page.goto("https://example.com/login")

        # Select an option from a dropdown
        self.page.select_option("#user-role", "admin")
        expect(self.page.locator("#user-role")).to_have_value("admin")