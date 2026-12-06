## PR #77 2026-12-05 @vanessagarciacruz
Requested : Claude. Update the user interface to a modern design with white, navy, and teal color palette\
Generated : 56 lines, update web_app.py\
Claimed : the app has an updated user interface while the functionality stays the same\
Verified : ran the app, created account, purchased tickets and checked that all tests passed\
Not verified : app works the same on codespace [moderate]

## PR #<76> 2026-12-04 @Weedle203
Requested: ChatGPT. Implement Issue #72 on the updated `main` repository: let signed-in users open event creation from Profile and publish, while blocking anonymous form access and submissions.
Generated: Updated `web_app.py` with session checks on the event form and publish routes, added a Create Event button to Profile, and updated `test_web_app.py` with logged-in publication and anonymous denial tests. Existing positive ticket-quantity behavior is preserved.
Claimed: A signed-in user can publish an event from Profile with its ticket quantity; anonymous GET and POST requests redirect to login and do not publish.
Verified: `python -m py_compile web_app.py test_web_app.py` passed; inspected route guards and test cases.
Not verified: Pytest and Flask were unavailable in this environment, so the tests and Codespace workflow were not run. [moderate]

## PR #75 2026-12-03 @llarriva
Requested: ChatGPT Work. Require a positive ticket quantity before event publication and save the submitted quantity with the event.
Generated: About 63 added lines across `event_organizer_event.py`, `web_app.py`, `test_event_organizer_event.py`, and `test_web_app.py`; validation and form changes plus unit and route-level tests.
Claimed: Events submitted without a quantity or with quantity 0 are rejected; quantity 50 was tested and is stored with the published event.
Verified: Ran the full pytest suite in Codespaces; all 55 tests passed in 1.59 seconds. The new unit and route-level checks cover missing quantity, zero quantity, and saving quantity 50.
Not verified: the final tagged `v1.0` release and other possible quantity values. [moderate]

## PR #71 2026-12-02 @vanessagarciacruz
Requested : Claude. Update order.py and web_app.py to allow 1010, 2010, and 3010 for payment card endings\
Generated : 16 lines, allow payment for certain card endings\
Claimed : the payment goes through\
Verified : tested with web app and user was able to buy tickets\
Not verified : tickets are removed from database accurately [moderate]

## PR #66 2026-11-22 @Khue-Do
Requested: ChatGPT. Update test_order.py to add unit tests for payment and ticket inventory integrity
Generated: 71 lines, add and update coverage for declined and pending payments, successful retries, duplicate requests, and inventory counts
Claimed: The tests pass
Verified: run with pytest
Not verified: Behavior in the deployed web app or with a live payment gateway. [moderate]

## PR #65 2026-11-22 #Khue-Do
Requested: ChatGPT. Update test_order.py for saved order details
Generated: 45 lines, add tests for pending, canceled, and refunded orders, expired order
Claimed: The test pass
Verified: run with pytest
Not verified: Integration with a real payment provider [moderate]

## PR #63 2026-11-22 @tylerlay
Requested : ChatGPT. Add tests for all six acceptance criteria of Issue #10 in test_web_app.py  
Generated : 124 lines, added and updated route/API-level tests for ticket history, event filtering, unpublished events, missing prices, and service timeouts  
Claimed : All acceptance criteria are covered and tests pass  
Verified : Ran individual tests and the full pytest suite with 49 tests passing. CI passed.  
Not verified : Behavior in a deployed web application. [moderate]

## PR #61 2026-11-22 @vanessagarciacruz
Requested : Claude. Update test_ticket_purchaser_account.py to implement tests for acceptance criteria\
Generated : 145 lines, helper functions and a test for each criteria\
Claimed : the tests pass\
Verified : ran tests and they all pass\
Not verified : page behavior on the web app aligns with updated tests

## PR #59 2026-11-21 @Weedle203
Requested: ChatGPT Work. Generate files and tests for the event, account, order, ticket, inventory, payment-integrity, and accessibility issues; leave `app.py` and `test_app.py` unchanged.\
Generated: Added `database.py`, `event_organizer_event.py`, `order.py`, `web_app.py`, and issue-specific tests; updated `ticket.py` and `ticket_purchaser_account.py`.\
Claimed: The files implement the supplied acceptance criteria, including ticket ownership, inventory checks, and accessible web forms.\
Verified: GitHub Actions ran pytest: 38 tests passed and 1 failed. The failing test was `test_event_pages_have_semantic_landmarks_labels_and_keyboard_focus_style`.\
Not verified: The test suite is not green. The failure shows `_FORM` rendered literal placeholders instead of the form fields; the fix and a passing rerun have not yet been verified. Full WCAG 2.1 AA compliance has not been audited.[moderate]

## PR #58 2026-11-21 @llarriva
Requested : ChatGPT Work. Generate ticket.py and test_ticket.py to generate unique tickets for successful purchases.
Generated : ticket.py 61 lines. test_ticket.py 115 lines.
Claimed : the test pass
Verified : CI passes
Not verified : ran all test in codespace [moderate]

## PR #32 2026-10-21 @Khue-Do
Requested : ChatGPT Work. Generate an ASCII sequence diagram for UC-01.
Generated: ASCII sequence diagram added to docs/architecture.md
Claimed: The diagram represents the saved-order flow.
Verified: Confirmed the diagram appears in the merged file on GitHub.
Not verified: The diagram matches the implemented code. No code tests were run.

## PR #54 2026-11-15 @vanessagarciacruz
Verification debt at M2: (blocking 9)\
Requested : Claude. Change UML design diagram to Mermaid code\
Generated : 66 lines, Mermaid code for UML diagram\
Claimed : the diagram will render\
Verified : opened file in GitHub website and checked that it renders\
Not verified : the diagram shows for the entire team

## PR #51 2026-11-06 @vanessagarciacruz
Verification debt at M2: (moderate 3)\
Requested : Claude. Change UML diagrams from ASCII to Mermaid code.\
Generated : 26 lines, Mermaid code that renders in GitHub.\
Claimed : the code will render\
Verified : opened file in GitHub website and checked that it renders\
Not verified : the file renders for the entire team

## PR #42 2026-11-04 @vanessagarciacruz
Verification debt at M2: (moderate 3)\
Requested : Claude. Generate code that implements issue 9 and create a test that checks the first use case.\
Generated : 63 lines, two files: ticket_purchaser_account.py and test_ticket_purchaser_account.py.\
Claimed : the test will pass\
Verified : opened file in GitHub actions and checked that it runs\
Not verified : the test actually passes

## PR #36 2026-11-02 @llarriva
Requested : Professor Zhao provided ci-flask-pytest.yml
Generated : 0 lines generated by AI. 16 lines provided. 
Claimed : Runs pytest using Ubuntu on all pushs on our repository.
Verified : green arrow on 11-02 on main.
Not verified : [minor] past pushes to repo since ci.yml had not been implemented yet.

## PR #16  2026-09-23 @vanessagarciacruz
Requested: Claude, a pytest test for Issue 9
Generated: 20 lines, one test function
Claimed: passes when user can sign in with email and password, then takes to home page
Verified: not yet verified
Not verified: passes with status code 200

## PR #16 2026-09-23 @llarriva
Verification debt at M1: (moderate 3)
Requested : ChatGPT Work. A pytest for publishing an event as an organizer (app.py)
Generated : 72 lines. Functions with different test scenarios
Claimed : passes with 1 example event information
Verified : ran it, passes all 5 test
Not verified : that it passes with different input for event information

## PR #16 2026-09-23 @Weedle203
Requested: ChatGPT Work, generate the minimal Flask code for the slice Organizer, and a pytest file with exactly five tests, one per acceptance check.
Generated: Two python files app.py and test_app.py.
Claimed: Syntax validation passed and all five test passed through direct execution.
Not verified: Did not run. Had another member run and test.

## PR #16 2026-09-23 @Khue-Do
Requested: ChatGPT Work, a pytest test for Issue 8
Generated: 18 lines, one test function
Claimed: fails now, passes when the backend correctly stores the order and changes its status to confirmed after a successful transaction.
Verified: ran it. Fails with TypeError
Not verified: it passes after implementation

## PR #16 2026-09-23 @tlay2
Verification debt at M1: (moderate 3)
Requested: ChatGpt Work, a pytest test for issue 10
Generated: 16 Lines , one test function
Claimed: An organizer can publish event information, including title, description, date, and location.
Verified: The request succeeds with one pytest.
Not verified: Authentication, authorization, input validation, persistence after reload, editing/deleting events, and whether the event is actually visible to users.
