## Pull requests

- #1 Added the MIT license and copyright notice for all five members.
- #13 Added comments to `app.py` explaining the functions and closed Issue #12.
- #23 Added the event publisher and ticket purchaser actors to `requirements.md`.
- #27 Added UC-01 with its five fields.
- #36 Added the GitHub Actions workflow to run pytest.
- #40 Added a Codespaces pytest setup and confirmed pytest ran there.
- #41 Added the Flask and pytest devcontainer configuration.
- #57 Added tasks to `plan.md`.
- #58 Implemented unique ticket generation and tests for Issue #17.
- #62 Added the verification log entry for PR #58 and fixed formatting.
- #68 Added tests based on Class 19.
- #69 Updated CI to include release branches for class 21.
- #74 Added project run instructions and two issues to `plan.md`.
- #75 Required a positive ticket quantity when publishing an event.
- #79 Added demo.md, added current #coverage for M4, and revised #running instructions
- #82 Added decisions0005 to take account for our UI changes

## Generated

- PR #58: ChatGPT Work generated 61 lines in `ticket.py` and 115 lines in `test_ticket.py`.
- PR #75: ChatGPT Work generated about 63 lines across `event_organizer_event.py`, `web_app.py`, `test_event_organizer_event.py`, and `test_web_app.py`.

## Verified
- PR #36 - Verification Log, 2026-11-02: 0 AI-generated lines; the 16-line workflow was provided by Professor Zhao. I checked current push was green before merging.
- PR #58 — Verification Log, 2026-11-21: CI passed. I did not run the full test suite in Codespaces.
- PR #75 — Verification Log, 2026-12-03: The full Codespaces pytest suite passed (55 tests); tests covered missing quantity, quantity 0, and saving quantity 50.
- I did not verify the final `v1.0` tag or other quantity values.

I would run the app more frequently on Codespace to identify problems and needed features faster.
