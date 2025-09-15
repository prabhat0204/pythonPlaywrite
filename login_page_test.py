import asyncio
from playwright.sync_api import sync_playwright
import pytest

URL = "https://example.com/login"
EXPECTED_TITLE = "Swag Labs"
USERNAME_LOCATOR = "input[name='username']"
PASSWORD_LOCATOR = "input[name='password']"
LOGIN_BUTTON_LOCATOR = "button[type='submit']"
VALID_CREDENTIALS = {"username": "valid_user", "password": "valid_pass"}
INVALID_CREDENTIALS = {"username": "invalid_user", "password": "invalid_pass"}
EXPECTED_ERROR_MESSAGE = "Invalid username or password."

class LoginPageTest:
    @pytest.fixture(scope="class", autouse=True)
    def setup_class(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.set_viewport_size({"width": 1280, "height": 720})
        self.page.goto(URL)

    def teardown_class(self):
        try:
            self.context.close()
            self.browser.close()
        except Exception as e:
            print(f"Error closing browser: {e}")
        finally:
            self.playwright.stop()

    def test_title(self):
        assert self.page.title() == EXPECTED_TITLE

    def test_basic_login_form(self):
        assert self.page.query_selector(USERNAME_LOCATOR).is_visible()
        assert self.page.query_selector(PASSWORD_LOCATOR).is_visible()
        assert self.page.query_selector(LOGIN_BUTTON_LOCATOR).is_visible()
        assert self.page.query_selector(USERNAME_LOCATOR).get_attribute("placeholder") == "Username"
        assert self.page.query_selector(PASSWORD_LOCATOR).get_attribute("placeholder") == "Password"

    def test_login_button_css_attributes(self):
        login_button = self.page.query_selector(LOGIN_BUTTON_LOCATOR)
        css_attributes = login_button.evaluate("el => window.getComputedStyle(el)")
        assert css_attributes.get_property_value("background-color") == "rgba(255, 0, 0, 1)"  # Example value

    def test_valid_login(self):
        self.page.fill(USERNAME_LOCATOR, VALID_CREDENTIALS["username"])
        self.page.fill(PASSWORD_LOCATOR, VALID_CREDENTIALS["password"])
        self.page.click(LOGIN_BUTTON_LOCATOR)
        assert self.page.url == "https://example.com/dashboard"  # Expected URL after successful login

    def test_invalid_login(self):
        self.page.fill(USERNAME_LOCATOR, INVALID_CREDENTIALS["username"])
        self.page.fill(PASSWORD_LOCATOR, INVALID_CREDENTIALS["password"])
        self.page.click(LOGIN_BUTTON_LOCATOR)
        self.page.wait_for_selector("text=" + EXPECTED_ERROR_MESSAGE)
        error_message = self.page.query_selector("text=" + EXPECTED_ERROR_MESSAGE)
        assert error_message.is_visible()
        assert self.page.url == URL  # Ensure the user remains on the login page