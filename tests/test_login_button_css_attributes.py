import asyncio
from playwright.async_api import async_playwright

# Expected CSS attribute values
EXPECTED_BACKGROUND_COLOR = 'rgb(0, 123, 255)'  # Example expected value
EXPECTED_COLOR = 'rgb(255, 255, 255)'  # Example expected value
EXPECTED_FONT_SIZE = '16px'  # Example expected value

async def test_login_button_css_attributes():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto('https://example.com/login')

        login_button = page.locator('button#login')  # Adjust the selector as needed

        # Validate the existence of the login button
        if await login_button.count() == 0:
            raise Exception("Login button not found")

        # Check CSS attributes
        background_color = await login_button.evaluate('element => getComputedStyle(element).backgroundColor')
        color = await login_button.evaluate('element => getComputedStyle(element).color')
        font_size = await login_button.evaluate('element => getComputedStyle(element).fontSize')

        # Assert the CSS attributes
        assert background_color == EXPECTED_BACKGROUND_COLOR, f"Expected background color: {EXPECTED_BACKGROUND_COLOR}, but got: {background_color}"
        assert color == EXPECTED_COLOR, f"Expected color: {EXPECTED_COLOR}, but got: {color}"
        assert font_size == EXPECTED_FONT_SIZE, f"Expected font size: {EXPECTED_FONT_SIZE}, but got: {font_size}"

        await context.close()
        await browser.close()

if __name__ == '__main__':
    asyncio.run(test_login_button_css_attributes())