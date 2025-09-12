from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        page.goto("http://example.com/products")  # Replace with the actual URL

        # Select the dropdown for sorting
        page.select_option("select#sort", "price_low_to_high")  # Replace with the actual selector and value

        # Wait for the products to be sorted
        page.wait_for_selector(".product")  # Replace with the actual product selector

        # Verify the product order
        products = page.query_selector_all(".product")  # Replace with the actual product selector
        prices = [float(product.query_selector(".price").inner_text().replace("$", "")) for product in products]  # Adjust selector for price

        # Check if prices are sorted
        assert prices == sorted(prices), "Products are not sorted by price from low to high"

    except AssertionError as e:
        print(f"Assertion Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)