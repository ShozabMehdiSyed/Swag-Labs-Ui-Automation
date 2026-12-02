"""BasePage: small helpers shared by every page object."""
import allure
from config.settings import BASE_URL


class BasePage:
    def __init__(self, page):
        self.page = page  # Playwright page

    @allure.step("Open {path}")
    def open(self, path=""):
        self.page.goto(BASE_URL + path)

    def click(self, locator):
        self.page.click(locator)

    def type_text(self, locator, text):
        self.page.fill(locator, text)

    def get_text(self, locator):
        return self.page.inner_text(locator)

    def is_visible(self, locator):
        return self.page.is_visible(locator)
