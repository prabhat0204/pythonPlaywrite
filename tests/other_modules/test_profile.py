from playwright.sync_api import sync_playwright, expect

def test_update_profile():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to profile page
            page.goto("https://example.com/profile")

            # Fill out profile form
            page.locator("#name").fill("John Doe")
            page.locator("#email").fill("john.doe@example.com")
            page.locator("#country").select_option("US")

            # Submit the form
            page.locator("#submit-button").click()

            # Validate success message
            expect(page.locator("#success-message")).to_have_text("Profile updated successfully")
        finally:
            browser.close()

def test_file_upload():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to profile page
            page.goto("https://example.com/profile")

            # Upload a file
            page.locator("#file-upload").set_input_files("path/to/file.jpg")

            # Validate file upload success
            expect(page.locator("#file-name")).to_have_text("file.jpg")
        finally:
            browser.close()

def test_multiple_tabs():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Open a new tab
            new_tab = context.new_page()
            new_tab.goto("https://example.com/other-page")

            # Validate content in the new tab
            expect(new_tab.locator("h1")).to_have_text("Other Page")

            # Switch back to the original tab
            page.bring_to_front()
            expect(page.locator("h1")).to_have_text("Profile Page")
        finally:
            browser.close()

def test_user_actions():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to profile page
            page.goto("https://example.com/profile")

            # Hover over an element
            page.locator("#hover-element").hover()
            expect(page.locator("#tooltip")).to_be_visible()

            # Perform keyboard input
            page.locator("#search-box").click()
            page.keyboard.type("Playwright")
            page.keyboard.press("Enter")
            expect(page.locator("#search-results")).to_have_text("Results for Playwright")

            # Drag and drop an element
            source = page.locator("#drag-source")
            target = page.locator("#drop-target")
            source.drag_to(target)
            expect(target.locator("#dropped-item")).to_be_visible()
        finally:
            browser.close()

def test_explicit_waits():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to profile page
            page.goto("https://example.com/profile")

            # Wait for an element to be visible
            page.wait_for_selector("#dynamic-element")
            expect(page.locator("#dynamic-element")).to_be_visible()

            # Wait for a specific text to appear
            page.wait_for_selector("text=Profile updated successfully")
            expect(page.locator("#success-message")).to_have_text("Profile updated successfully")
        finally:
            browser.close()