from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = 'input[name="username"]'
        self.password_locator = 'input[name="password"]'
        self.login_button_locator = 'button[type="submit"]'
        self.error_message_locator = '.error-message'

    def fill_username(self, username: str):
        self.page.fill(self.username_locator, username)

    def fill_password(self, password: str):
        self.page.fill(self.password_locator, password)

    def submit_login(self):
        self.page.click(self.login_button_locator)

    def get_error_message(self) -> str:
        return self.page.text_content(self.error_message_locator)

    def is_username_visible(self) -> bool:
        return self.page.is_visible(self.username_locator)

    def is_password_visible(self) -> bool:
        return self.page.is_visible(self.password_locator)

    def is_login_button_visible(self) -> bool:
        return self.page.is_visible(self.login_button_locator)

    def get_username_placeholder(self) -> str:
        return self.page.get_attribute(self.username_locator, 'placeholder')

    def get_password_placeholder(self) -> str:
        return self.page.get_attribute(self.password_locator, 'placeholder')