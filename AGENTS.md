# AGENTS.md

Instructions for agents working in this repository.

## Tests

Test list first. Search for the tests that already cover each criterion before planning any. Then for each test you'll add, find the closest existing test and extend it where it already sets up the case. The new test names that closest test and why it cannot be extended.

Every test is quick or deep: mark it `pytest.mark.quick` or `pytest.mark.deep` (or set
`pytestmark` for its module). A quick test is hermetic (no network, no wall-clock sleeps or
timing assertions), deterministic, and tests the relay at its public seam. Everything else is
deep. `make quick` runs on every change, locally and in CI; `make deep` runs once before a change
is called done.
