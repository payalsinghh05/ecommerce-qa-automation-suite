# Defect & Bug Report — Swag Labs (SauceDemo)

## Bug ID: BUG_001
* **Title:** Incorrect product thumbnail images displayed for `problem_user`
* **Module:** Inventory / Product Catalog
* **Severity:** High | **Priority:** High
* **Status:** Open (Assigned to Frontend Team)
* **Environment:** Windows 11, Google Chrome (Latest), URL: `https://saucedemo.com`
* **Steps to Reproduce:**
  1. Navigate to `https://saucedemo.com`.
  2. Enter Username: `problem_user` and Password: `secret_sauce`.
  3. Click **Login** and observe the product catalog images.
* **Expected Result:** Each product (Backpack, Bike Light, Bolt T-Shirt) should display its corresponding product photo.
* **Actual Result:** Every product card displays the exact same placeholder dog image (`sl-404.jpg`).

---

## Bug ID: BUG_002
* **Title:** Product sort dropdown fails to reorder items for `problem_user`
* **Module:** Inventory Sorting
* **Severity:** Medium | **Priority:** Medium
* **Status:** Open
* **Steps to Reproduce:**
  1. Log in using `problem_user` / `secret_sauce`.
  2. Click the top-right sort dropdown and select **Price (low to high)**.
* **Expected Result:** Products should reorder ascending by price starting at `$7.99`.
* **Actual Result:** The product list remains unchanged in default alphabetical order.

---

## Bug ID: BUG_003
* **Title:** Last Name input field overwrites First Name field during Checkout (`problem_user`)
* **Module:** Checkout Information Form
* **Severity:** Critical | **Priority:** High
* **Status:** Open
* **Steps to Reproduce:**
  1. Log in as `problem_user`, add an item to the cart, and click **Checkout**.
  2. Type `Rahul` into the **First Name** field.
  3. Type `Sharma` into the **Last Name** field and click **Continue**.
* **Expected Result:** First Name holds `Rahul`, Last Name holds `Sharma`, and user advances to Checkout Overview.
* **Actual Result:** Typing in Last Name overwrites the First Name field, triggering `"Error: Last Name is required"` and blocking checkout completion.
