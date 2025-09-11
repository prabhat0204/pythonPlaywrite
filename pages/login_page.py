from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def fill_username(self, username: str):
        self.page.fill('input[name="username"]', username)

    def fill_password(self, password: str):
        self.page.fill('input[name="password"]', password)

    def click_login_button(self):
        self.page.click('button[type="submit"]')

    def get_error_message(self) -> str:
        return self.page.inner_text('.error-message')

    def is_field_visible(self, field: str) -> bool:
        return self.page.is_visible(field)

    def get_css_property(self, selector: str, property_name: str) -> str:
        return self.page.evaluate(f"window.getComputedStyle(document.querySelector('{selector}')).getPropertyValue('{property_name}')")