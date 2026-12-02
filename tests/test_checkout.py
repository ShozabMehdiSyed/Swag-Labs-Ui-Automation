from pytest_bdd import scenarios, given, when, then, parsers

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

scenarios("../features/checkout.feature")


@given(parsers.parse('I add the "{product_key}" product from Database to the cart'))
def add_product_from_db(page, data, product_key):
    product_name = data.get_product_name(product_key)  # data from Database
    inventory_page = InventoryPage(page)              # POM object
    inventory_page.add_to_cart(product_name)


@given("I open the cart")
def open_cart(page):
    inventory_page = InventoryPage(page)              # POM object
    inventory_page.open_cart()


@given("I click checkout")
def click_checkout(page):
    cart_page = CartPage(page)                        # POM object
    cart_page.click_checkout()


@when(parsers.parse('I fill the checkout form with Redis data "{data_key}"'))
def fill_form_from_redis(page, data, data_key):
    customer = data.get_checkout_data(data_key)       # data from LIVE Redis
    checkout_page = CheckoutPage(page)                # POM object
    checkout_page.fill_form(customer["first_name"],
                            customer["last_name"],
                            customer["postal_code"])


@when("I click continue")
def click_continue(page):
    checkout_page = CheckoutPage(page)                # POM object
    checkout_page.click_continue()


@when("I click finish")
def click_finish(page):
    checkout_page = CheckoutPage(page)                # POM object
    checkout_page.click_finish()


@then(parsers.parse('I should see the order message "{message}"'))
def check_success(page, message):
    checkout_page = CheckoutPage(page)                # POM object
    assert checkout_page.get_success_message() == message


@then(parsers.parse('I should see the checkout error "{error}"'))
def check_error(page, error):
    checkout_page = CheckoutPage(page)                # POM object
    assert checkout_page.get_error() == error
