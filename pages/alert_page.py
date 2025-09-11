import asyncio
from playwright.async_api import async_playwright

class AlertPage:
    def __init__(self, page):
        self.page = page
        self.alert_button_selector = 'button#alert'
        self.confirm_button_selector = 'button#confirm'
        self.prompt_button_selector = 'button#prompt'
        self.dropdown_selector = 'select#dropdown'
        self.new_tab_button_selector = 'button#new_tab'
        self.hover_element_selector = 'div#hover_element'
        self.drag_source_selector = 'div#drag_source'
        self.drag_target_selector = 'div#drag_target'

    async def accept_alert(self):
        await self.page.click(self.alert_button_selector)
        dialog = await self.page.expect_dialog()
        await dialog.accept()

    async def dismiss_alert(self):
        await self.page.click(self.confirm_button_selector)
        dialog = await self.page.expect_dialog()
        await dialog.dismiss()

    async def get_alert_text(self):
        await self.page.click(self.prompt_button_selector)
        dialog = await self.page.expect_dialog()
        return await dialog.message()

    async def select_option(self, option):
        await self.page.select_option(self.dropdown_selector, option)

    async def open_new_tab(self):
        await self.page.click(self.new_tab_button_selector)
        new_page = await self.page.context.wait_for_event('page')
        return new_page

    async def switch_to_tab(self, index):
        pages = self.page.context.pages
        if index < len(pages):
            await pages[index].bring_to_front()

    async def hover(self):
        await self.page.hover(self.hover_element_selector)

    async def drag_and_drop(self):
        source = self.page.locator(self.drag_source_selector)
        target = self.page.locator(self.drag_target_selector)
        await source.drag_to(target)

    async def type_text(self, selector, text):
        await self.page.fill(selector, text)

async def run_alert_tests():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        alert_page = AlertPage(page)

        await page.goto('http://example.com/alert_page')
        await alert_page.accept_alert()
        alert_text = await alert_page.get_alert_text()
        print(f'Alert text: {alert_text}')
        await alert_page.dismiss_alert()

        await alert_page.select_option('option_value')
        new_tab = await alert_page.open_new_tab()
        await new_tab.goto('http://example.com/new_tab_page')
        await alert_page.switch_to_tab(0)

        await alert_page.hover()
        await alert_page.drag_and_drop()
        await alert_page.type_text('input#text_field', 'Sample text')

        await browser.close()

if __name__ == '__main__':
    asyncio.run(run_alert_tests())