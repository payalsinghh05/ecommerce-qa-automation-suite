from playwright.sync_api import sync_playwright

def run_qa_tests():
    with sync_playwright() as p:
        # Launch Chrome browser in visible mode so you can watch the test run
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # TEST 1: Negative Login Test (Invalid Password)
        print("Running Test 1: Invalid Login Check...")
        page.goto("https://saucedemo.com")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "wrong_password")
        page.click("#login-button")
        error_text = page.locator("[data-test='error']").inner_text()
        assert "Username and password do not match" in error_text
        print("PASS: Error message verified ->", error_text)

        # TEST 2: Positive Login Test (Valid Credentials)
        print("\nRunning Test 2: Valid Login Check...")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        assert "inventory.html" in page.url
        print("PASS: Successfully logged in to Inventory page.")

        # TEST 3: Add Item to Cart & Verify Badge
        print("\nRunning Test 3: Add to Cart Functional Check...")
        page.click("#add-to-cart-sauce-labs-backpack")
        cart_count = page.locator(".shopping_cart_badge").inner_text()
        assert cart_count == "1"
        print("PASS: Item added to cart. Cart badge count =", cart_count)

        browser.close()
        print("\nAll automated QA checks completed successfully!")

if __name__ == "__main__":
    run_qa_tests()
