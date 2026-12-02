Feature: Login
  As a customer I want to log in so that I can shop.

  Scenario Outline: Login using users stored in Excel
    Given I am on the login page
    When I login with "<user_key>" user from Excel
    Then I should see the "<result>" result

    Examples:
      | user_key      | result                                                                        |
      | standard_user | Products                                                                      |
      | locked_user   | Epic sadface: Sorry, this user has been locked out.                           |
      | invalid_user  | Epic sadface: Username and password do not match any user in this service     |

  Scenario Outline: Login with data written directly in the feature file
    Given I am on the login page
    When I login with username "<username>" and password "<password>"
    Then I should see the "<result>" result

    Examples:
      | username      | password     | result                                              |
      | standard_user | secret_sauce | Products                                            |
      |               | secret_sauce | Epic sadface: Username is required                  |
      | standard_user |              | Epic sadface: Password is required                  |
