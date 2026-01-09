# File Name: conftest.py
import pytest
from playwright.sync_api import sync_playwright

# Yeh Fixture browser kholega aur Login karke dega
@pytest.fixture(scope="function")
def logged_in_page():
    with sync_playwright() as p:
        # 1. Browser Start (Headless=False taaki dikhe)
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        # --- SETUP: Login Process ---
        print("\n🔵 Fixture: Logging in...")
        page.goto("https://www.saucedemo.com/")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        # Check karo login hua ya nahi (wait for inventory)
        page.wait_for_selector(".inventory_list")

        # 2. YIELD: Page object ko Test file ke hawale karo
        yield page 

        # --- TEARDOWN: Test khatam hone ke baad ---
        print("\n🔴 Fixture: Closing Browser...")
        context.close()
        browser.close()