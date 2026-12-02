from pytest_bdd import scenarios, when, then, parsers

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

scenarios("../features/inventory.feature")


@when(parsers.parse('I sort products by "{option}"'))
def sort_products(page, option):
    inventory_page = InventoryPage(page)              # POM object
    inventory_page.sort_by(option)


@then(parsers.parse('the first product should be "{first_product}"'))
def check_first_product(page, first_product):
    inventory_page = InventoryPage(page)              # POM object
    assert inventory_page.get_first_product_name() == first_product


@when(parsers.parse('I add the "{product_key}" product from Database to the cart'))
def add_product_from_db(page, data, product_key):
    product_name = data.get_product_name(product_key)  # data from Database
    inventory_page = InventoryPage(page)              # POM object
    inventory_page.add_to_cart(product_name)


@then(parsers.parse('the cart badge should show "{count}"'))
def check_cart_badge(page, count):
    inventory_page = InventoryPage(page)              # POM object
    assert inventory_page.get_cart_count() == count


@when("I open the cart")
def open_cart(page):
    inventory_page = InventoryPage(page)              # POM object
    inventory_page.open_cart()


@then(parsers.parse('the cart should contain the "{product_key}" product from Database'))
def check_cart_contains(page, data, product_key):
    product_name = data.get_product_name(product_key)  # data from Database
    cart_page = CartPage(page)                        # POM object
    assert product_name in cart_page.get_item_names()
