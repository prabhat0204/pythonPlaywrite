import asyncio
from playwright.sync_api import sync_playwright, Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input: Locator = page.locator("input[name='username']")
        self.password_input: Locator = page.locator("input[name='password']")
        self.login_button: Locator = page.locator("button[type='submit']")
        self.dashboard_element: Locator = page.locator("div.dashboard")

    def fill_username(self, username: str):
        self.username_input.fill(username)

    def fill_password(self, password: str):
        self.password_input.fill(password)

    def submit(self):
        self.login_button.click()

    def is_logged_in(self) -> bool:
        return self.dashboard_element.is_visible()

def run_login_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto("https://example.com/login")
            login_page = LoginPage(page)

            login_page.fill_username("testuser")
            login_page.fill_password("password123")
            login_page.submit()

            assert login_page.is_logged_in(), "Login failed, dashboard not visible."

        except Exception as e:
            print(f"An error occurred during the login test: {e}")
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    run_login_test()