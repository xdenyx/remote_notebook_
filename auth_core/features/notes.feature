Feature: Note Management
  As a logged-in user
  I want to manage my notes
  So that I can organize my information

  Scenario: User creates a new note
    Given a logged-in user with email "dtereta@test.com"
    When the user creates a note with title "My BDD Note" and content "Hello world"
    Then the response success should be true
    And the user notes list should contain "My BDD Note"

  Scenario: User filters notes by title
    Given a logged-in user with email "dtereta@test.com"
    And the user has a note titled "Клавиатура"
    And the user has a note titled "Мышь"
    When the user filters notes by title "Клав"
    Then the notes list should contain "Клавиатура"
    And the notes list should not contain "Мышь"

  Scenario: User tries to create a note without a title
    Given a logged-in user with email "dtereta@test.com"
    When the user creates a note with title "" and content "Что-то там"
    Then the response success should be false