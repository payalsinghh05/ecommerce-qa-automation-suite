# E-Commerce Web & Automation QA Testing Suite

An end-to-end Software Quality Assurance (QA) portfolio project testing the **Swag Labs (`saucedemo.com`)** web application across manual test design, defect lifecycle reporting, and Python Playwright browser automation.

## Project Contents
1. **`Test_Cases.xlsx`**: 15 structured manual test cases (Positive, Negative, Boundary, and End-to-End Checkout scenarios).
2. **`Bug_Report.md`**: Detailed defect reports documenting reproduction steps, expected vs. actual behavior, and Severity/Priority ratings.
3. **`login_automation.py`**: Automated browser regression script built with Python and Playwright to validate authentication and shopping cart flows.

## How to Run the Automation Script
1. Install Python (3.9+) and Playwright:
   ```bash
   pip install playwright
   playwright install chromium
   ```
2. Run the test suite:
   ```bash
   python login_automation.py
   ```
