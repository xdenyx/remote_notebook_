Feature: User Authentication

  Scenario: Successful Login
    Given a registered user with email "bdd@test.com" and password "pass"
    When the user sends a login request with email "bdd@test.com" and password "pass"
    Then the response status code should be 200
    And the response should contain success true

  Scenario: Failed Login
    Given a registered user with email "bdd1@test.com" and password "pass123"
    When the user sends a login request with email "bdd1@test.com" and password "wrongpass"
    Then the response status code should be 401
    And the response should contain success false