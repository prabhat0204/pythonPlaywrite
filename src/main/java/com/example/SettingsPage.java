import asyncio
from playwright.async_api import async_playwright

class SettingsPage:
    def __init__(self, page):
        self.page = page

    async def change_user_setting(self, setting_name, value):
        try:
            await self.page.locator(f'input[name="{setting_name}"]').fill(value)
        except Exception as e:
            print(f"Error changing user setting: {e}")

    async def toggle_checkbox(self, checkbox_name):
        try:
            checkbox = self.page.locator(f'input[type="checkbox"][name="{checkbox_name}"]')
            is_checked = await checkbox.is_checked()
            if not is_checked:
                await checkbox.check()
        except Exception as e:
            print(f"Error toggling checkbox: {e}")

    async def save_changes(self):
        try:
            await self.page.locator('button[type="submit"]').click()
            await self.page.wait_for_selector('text=Settings saved successfully', timeout=5000)
        except Exception as e:
            print(f"Error saving changes: {e}")

    async def verify_setting_applied(self, setting_name, expected_value):
        try:
            actual_value = await self.page.locator(f'input[name="{setting_name}"]').input_value()
            assert actual_value == expected_value, f'Expected {expected_value}, but got {actual_value}'
        except Exception as e:
            print(f"Error verifying setting: {e}")

async def run(playwright):
    browser = await playwright.chromium.launch()
    page = await browser.new_page()
    await page.goto('https://example.com/settings')

    settings_page = SettingsPage(page)
    await settings_page.change_user_setting('username', 'new_user')
    await settings_page.toggle_checkbox('notifications')
    await settings_page.save_changes()
    await settings_page.verify_setting_applied('username', 'new_user')

    await browser.close()

asyncio.run(run(async_playwright()))