"""Inventory (products) page object."""
import allure
from playwright.sync_api import expect
from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = ".title"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    ITEM_NAMES = ".inventory_item_name"
    CART_LINK = ".shopping_cart_link"
    CART_BADGE = ".shopping_cart_badge"

    def wait_until_loaded(self):
        title = self.page.locator(self.TITLE)
        expect(title).to_be_visible()
        expect(title).to_have_text("Products")

    @allure.step("Sort products by '{option}'")
    def sort_by(self, option):
        self.page.select_option(self.SORT_DROPDOWN, label=option)

    def get_first_product_name(self):
        return self.page.locator(self.ITEM_NAMES).first.inner_text()

    @allure.step("Add '{product_name}' to cart")
    def add_to_cart(self, product_name):
        self.click(f'.inventory_item:has-text("{product_name}") button')

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    @allure.step("Open cart")
    def open_cart(self):
        self.click(self.CART_LINK)
