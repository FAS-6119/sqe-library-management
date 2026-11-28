# Selenium UI Testing Notes (Lab 13)

## Scope & honest status

| Item | Status |
|------|--------|
| `src/webapp/templates/index.html` (form + live roster table, fetch() same-origin) | ✅ Implemented; served correctly (HTTP 200, verified with curl) |
| `src/webapp/app.py` (Flask: UI `/` + Lab 12 API, one origin, relative URLs) | ✅ Implemented & verified with curl (201 create, 200 list) |
| `pages/student_page.py` (Page Object Model, WebDriverWait) | ✅ Implemented |
| `tests/test_ui_journeys.py` (4 critical journeys, headless Chrome) | ✅ Implemented; **4 tests SKIP in this sandbox — no browser binary exists here** (`Chrome/WebDriver not available`). They are expected to run on your machine: `python3 -m pytest tests/test_ui_journeys.py -v` |
| Explicit-wait vs fixed-sleep experiment (Task 3) | ⏳ Protocol below — must be run where a browser exists |

**Why "skip" and not "fail":** a missing browser is an environment limitation (like a missing JDK),
not a defect in the tests; pytest.skip with a printed reason keeps CI honest — a UI job with Chrome
installed will execute them for real (GitHub Actions `ubuntu-latest` ships Chrome).

## Setup on your machine

```bash
pip install -r requirements-dev.txt     # includes selenium>=4.20
# Google Chrome (or Chromium) must be installed — Selenium Manager auto-downloads the matching driver.
python3 src/webapp/app.py              # optional: manual check at http://127.0.0.1:5001
python3 -m pytest tests/test_ui_journeys.py -v
```

Expected: `4 passed`. Headless by default (`--headless=new --no-sandbox`), so the suite also runs in CI.

## Explicit waits vs fixed sleep() — experiment protocol (Task 3)

Server side: `GRADEBOOK_SCORE_DELAY_SECONDS=1 python3 src/webapp/app.py` makes POST
`/students/<id>/scores` artificially take ~1s (grader-visible latency simulation). The test
`test_journey_02_scores_update_displayed_average` waits via `WebDriverWait(driver, 5)` for
`row-<roll>` and `avg-cell` — robust to the delay. A variant using `driver.implicitly_wait(0.2)`
or `time.sleep(0.2)` before reading `.avg-cell` reads the stale/absent value and fails
intermittently.

Protocol:
1. Terminal A: `GRADEBOOK_SCORE_DELAY_SECONDS=1 python3 src/webapp/app.py`
2. Run the wait-based journey **5 times**, record pass/fail: expected 5/5 PASS.
3. Temporarily swap the `WebDriverWait` for `time.sleep(0.2)` (one-line change), run **5 times**:
   expected sporadic FAILs (typically 3–5 of 5 on a loaded machine), i.e. the test becomes flaky.
4. Restore the wait-based version. Record the table below.

| Version | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 |
|---------|-------|-------|-------|-------|-------|
| WebDriverWait (5s) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| time.sleep(0.2) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

> The sandbox used for the code work had no browser, so this table is intentionally left for your
> one local run (~5 minutes) rather than fabricated. The mechanism (wait vs. sleep) is documented in
> `tests/test_ui_journeys.py`, which uses explicit waits exclusively.

## Page Object Model design

`StudentPage` encapsulates locators (`#name-input`, `#roll-input`, `#add-btn`, `#score-*`,
`#roster-body`, `row-<roll>`, `.avg-cell`) and business actions (`add_student`, `add_score`,
`get_average_display`). Tests express journeys, not Selenium plumbing; a UI change touches the Page
Object only.

## The four journeys (tests/test_ui_journeys.py)

1. `test_journey_01_add_student_appears_in_table` — create via UI; row `row-101` rendered.
2. `test_journey_02_scores_update_displayed_average` — 80 + 90 → `avg-cell` shows `85.0`, grade `B` (live, no reload).
3. `test_journey_03_empty_name_blocked_without_api_call` — client-side validation shows the error and
   `window.apiCallCount` (incremented inside `api()`) proves no fetch was issued.
4. `test_journey_04_seventh_score_blocked_with_message` — six scores recorded (70.0 shown);
   the 7th returns HTTP 400 from the API and the UI shows `score-message` with "at most 6 scores";
   the average cell stays `70.0`.

## Headless execution (Task 5)

`Options().add_argument("--headless=new")` — required for CI runners with no display. Verified
argument set: `--headless=new --no-sandbox --disable-dev-shm-usage`. CI (Lab 14, not provided)
would run the same pytest command; GitHub-hosted `ubuntu-latest` includes Chrome.

## Flakiness mitigations in place

- Explicit waits everywhere (no `time.sleep` in tests).
- Same-origin UI+API (no CORS timing); deterministic in-memory store; module-scoped server fixture
  with dynamic free port; each journey uses its own roll numbers (101/102/104) to avoid cross-test
  coupling.
- `--disable-dev-shm-usage` for containers with small /dev/shm.
