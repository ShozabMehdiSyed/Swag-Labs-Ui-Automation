from pytest_bdd import scenarios, when, then, parsers

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

scenarios("../features/login.feature")


@when(parsers.parse('I login with "{user_key}" user from Excel'))
def login_with_excel_user(page, data, user_key):
    user = data.get_user(user_key)                    # data from Excel
    login_page = LoginPage(page)     #obj                 # POM object
    login_page.login(user["username"], user["password"])


# parsers.re is used so that EMPTY values (username "" ) also match
@when(parsers.re(r'I login with username "(?P<username>.*)" and password "(?P<password>.*)"'))
def login_with_typed_data(page, username, password):
    login_page = LoginPage(page)                      # POM object
    login_page.login(username, password)


@then(parsers.parse('I should see the "{result}" result'))
def check_login_result(page, result):
    if result == "Products":
        inventory_page = InventoryPage(page)          # POM object
        inventory_page.wait_until_loaded()
    else:
        login_page = LoginPage(page)                  # POM object
        assert login_page.get_error() == result
