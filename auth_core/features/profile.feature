Feature: User Profile Management

  Scenario: User successfully updates profile
    Given a logged-in user with email "dtereta@bdd.com"
    When the user updates profile with first_name "Denys" and last_name "Tereta"
    Then the response success should be true
    And the database should contain first_name "Denys"

  Scenario: User tries to save invalid data
    Given a logged-in user with email "dtereta@bdd.com"
    When the user updates profile with invalid first_name "D"
    Then the response success should be false
    And the response error should contain "Ім'я занадто коротке"

  Scenario: User tries to save profile with numbers in name
    Given a logged-in user with email "dtereta@bdd.com"
    When the user updates profile with invalid first_name "Denys123"
    Then the response success should be false
    And the response error should contain "не може містити цифри"

  Scenario: User tries to save a birth date in the future
    Given a logged-in user with email "dtereta@bdd.com"
    When the user updates profile with first_name "Denys" and future_birth_date "2050-12-12"
    Then the response success should be false
    And the response error should contain "не може бути у майбутньому"