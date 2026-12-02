"""Steps shared by several feature files.
Each step creates the page objects it needs (e.g. LoginPage(page))."""
from pytest_bdd import given, parsers

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@given("I am on the login page")
def open_login_page(page):
    login_page = LoginPage(page)          # <-- POM object created here
    login_page.open_page()


@given(parsers.parse('I am logged in as "{user_key}" from Excel'))
def login_from_excel(page, data, user_key):
    user = data.get_user(user_key)        # <-- data from Excel

    login_page = LoginPage(page)          # <-- POM object created here
    login_page.open_page()
    login_page.login(user["username"], user["password"])

    inventory_page = InventoryPage(page)  # <-- POM object created here
    inventory_page.wait_until_loaded()
