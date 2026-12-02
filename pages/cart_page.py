"""Cart page object."""
import allure
from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = ".cart_item .inventory_item_name"
    CHECKOUT_BUTTON = "#checkout"

    def get_item_names(self):
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    @allure.step("Click checkout")
    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
