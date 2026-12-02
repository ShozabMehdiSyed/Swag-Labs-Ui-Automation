"""Checkout page object (form + finish)."""
import allure
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    FINISH_BUTTON = "#finish"
    ERROR = "[data-test='error']"
    SUCCESS = ".complete-header"

    @allure.step("Fill checkout form")
    def fill_form(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    @allure.step("Click continue")
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Click finish")
    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    def get_error(self):
        return self.get_text(self.ERROR)

    def get_success_message(self):
        return self.get_text(self.SUCCESS)
