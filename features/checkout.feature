Feature: Checkout
  Form submission using customer data stored in Redis.

  Background:
    Given I am logged in as "standard_user" from Excel
    And I add the "backpack" product from Database to the cart
    And I open the cart
    And I click checkout

  Scenario: Complete an order with valid customer data
    When I fill the checkout form with Redis data "valid"
    And I click continue
    And I click finish
    Then I should see the order message "Thank you for your order!"

  Scenario Outline: Checkout form validation
    When I fill the checkout form with Redis data "<data_key>"
    And I click continue
    Then I should see the checkout error "<error>"

    Examples:
      | data_key      | error                            |
      | missing_first | Error: First Name is required    |
      | missing_last  | Error: Last Name is required     |
      | missing_zip   | Error: Postal Code is required   |
