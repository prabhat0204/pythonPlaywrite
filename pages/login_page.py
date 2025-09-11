from playwright.async_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = 'input[name="username"]'
        self.password_locator = 'input[name="password"]'
        self.login_button_locator = 'button[type="submit"]'
        self.error_message_locator = '.error-message'

    async def fill_username(self, username):
        await self.page.fill(self.username_locator, username)

    async def fill_password(self, password):
        await self.page.fill(self.password_locator, password)

    async def click_login(self):
        await self.page.click(self.login_button_locator)

    async def is_error_visible(self):
        return await self.page.is_visible(self.error_message_locator)

    async def get_login_button_css_attribute(self, property_name):
        return await self.page.locator(self.login_button_locator).evaluate(
            "el => getComputedStyle(el).getPropertyValue(arguments[0])", property_name
        )

    async def handle_alerts(self):
        await self.page.on('dialog', lambda dialog: dialog.accept())

    async def select_dropdown_option(self, selector, value):
        await self.page.locator(selector).select_option(value)

    async def wait_for_element(self, selector):
        await self.page.wait_for_selector(selector)

    async def open_new_tab(self):
        return await self.page.context.new_page()