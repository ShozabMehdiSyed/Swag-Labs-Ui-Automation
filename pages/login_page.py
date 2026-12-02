"""Login page object."""
import allure
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR = "[data-test='error']"

    @allure.step("Open login page")
    def open_page(self):
        self.open("/")

    @allure.step("Login with username '{username}'")
    def login(self, username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error(self):
        return self.get_text(self.ERROR)
