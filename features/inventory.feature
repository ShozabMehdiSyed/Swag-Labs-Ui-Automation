Feature: Inventory
  As a logged in customer I want to sort products and add them to the cart.

  Background:
    Given I am logged in as "standard_user" from Excel

  Scenario Outline: Sort products
    When I sort products by "<option>"
    Then the first product should be "<first_product>"

    Examples:
      | option              | first_product                       |
      | Name (A to Z)       | Sauce Labs Backpack                 |
      | Name (Z to A)       | Test.allTheThings() T-Shirt (Red)   |
      | Price (low to high) | Sauce Labs Onesie                   |
      | Price (high to low) | Sauce Labs Fleece Jacket            |

  Scenario Outline: Add a product (name comes from the Database) to the cart
    When I add the "<product_key>" product from Database to the cart
    Then the cart badge should show "1"
    When I open the cart
    Then the cart should contain the "<product_key>" product from Database

    Examples:
      | product_key |
      | backpack    |
      | bike_light  |
