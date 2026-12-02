"""Steps shared by several feature files.
Each step creates the page objects it needs (e.g. LoginPage(page))."""
from pytest_bdd import given, parsers

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


