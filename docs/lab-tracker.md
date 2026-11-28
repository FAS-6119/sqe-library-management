# Master Progress Tracker — SQE Lab Series (final state, 2026-11-28)

Legend: NOT STARTED → ANALYZED → IN PROGRESS → IMPLEMENTED → TESTED → DOCUMENTED → VERIFIED → READY FOR SUBMISSION

| Lab | Title | Status | Evidence |
|-----|-------|--------|----------|
| Lab 01 | GitHub Repository & SQE Project Setup | **VERIFIED** | Repo + structure; README/.gitignore/LICENSE; issues #1–#3 (pre-existing, kept); labels created (bug, enhancement, testing, documentation, high-priority, quality + 10 severity/priority/type/status); **Project board + branch protection = your 10-min browser step** (token lacks write scopes) |
| Labs 1&2 | Repo setup: branch protection, templates, CONTRIBUTING, Project board | **READY FOR SUBMISSION** | templates committed (#4); branch protection/merge-method toggle = your browser step; `docs/workflow-notes.md` (incl. real commit-log excerpt & conflict write-up) |
| Lab 02 | Branching, Commits, PRs, conflicts, rebase | **READY FOR SUBMISSION** | 15 merged squash PRs; 15 lab branch refs re-pushed from real PR head commits (workflow-notes §Branch provenance); linear main verified; conflict + commit hygiene documented; rebase practice honestly documented (see workflow-notes) |
| Lab 03 | GitHub Issues as Defect Management | **VERIFIED** | 5 defects filed (#7,#8,#9,#10,#11) + #12 found later; triage-log; #7,#8,#9 fixed via PRs #13–#15; #10,#11 wontfix (documented); milestone `v0.2 — Grade Statistics` 6/6 closed; regression notes on issues |
| Lab 03 (ref) | GradeBook Requirements Specification | **VERIFIED** | REQ-1…REQ-13 anchored in RTM/tests |
| Lab 04 | Test Planning & Test Cases (IEEE 829) | **VERIFIED** | `docs/test-plan.md`, `docs/test-cases.md` (14 cases, pre/post-fix execution), `docs/rtm.md` (2 gaps closed: TC-013, TC-014), `reports/lab04-*.txt` (10→13→14) |
| Lab 05 | Equivalence Partitioning | **VERIFIED** | `docs/ep-analysis.md`, `tests/test_letter_grade.py`, `test_roster.py`, `test_validate_name.py`, 47→78 tests green, `reports/lab05-pytest-run.txt` |
| Lab 06 | Boundary Value Analysis | **VERIFIED** | `docs/bva-analysis.md`, `tests/test_letter_grade_bva.py` (18 cases), #12 found & fixed; 78→105 green; `reports/lab06-*.txt` |
| Lab 07 | Unit Testing (fixtures, mocks) | **VERIFIED** | shared fixtures w/ scope comments (`conftest.py`), `test_roster_average.py`, `test_persistence.py` (mocked open + GradeBookIOError), parametrized sweep, `pytest.ini`, `docs/unit-testing-notes.md` |
| Lab 08 | Test-Driven Development | **VERIFIED** | `rank_students()` via 5 cycles (13 ordered commits), `docs/tdd-log.md`, red/green/refactor logs in `reports/lab08-*.txt`, merged PR #19 |
| Lab 09 | Code Review via PRs | **VERIFIED** | `docs/code-review-checklist.md` (checklist + retrospective); PR #20: 7 inline comments incl. 1 suggestion block, Request-changes flow (own-PR restriction documented), fixes `71693f6`, 7/7 threads resolved, merged |
| Lab 10 | Static Analysis (SonarCloud) | **IN PROGRESS — manual step** | `sonar-project.properties`; ruff pre-triage (7 findings fixed); `.github/workflows/sonar.yml` (manual one-off scan via SONAR_TOKEN); `docs/sonar-findings.md`; **first scan + Quality Gate screenshot = your sonarcloud.io step** |
| Lab 11 | Automated Test Coverage | **VERIFIED** | 82% → **100% line, 60/60 branch**; `docs/coverage-notes.md`; gate `--cov-fail-under=85` in `pytest.ini`, proven exit≠0 at 71.63% and exit=0 at 100% (`reports/lab11-gate-*.txt`) |
| Lab 12 | API Testing (Flask track) | **VERIFIED** | `src/api/app.py` (5 endpoints; 201/200/400/404/409); 23 API tests; `docs/api-exploration.md` + `reports/lab12-curl-session.txt` (real curl); suite 141 passed, cov 98% |
| Lab 13 | Selenium UI Testing | **IMPLEMENTED — run locally** | `src/webapp/`, `pages/student_page.py` (POM + WebDriverWait), `tests/test_ui_journeys.py` (4 journeys, skip w/o browser), `docs/selenium-notes.md`; curl-verified end-to-end |
| Lab 14 | CI/CD (GitHub Actions) | **SKIPPED — not required** | Instructor has not asked for it (student confirmed 2026-11-28); excluded from submission |
| Lab 15 | Defect Lifecycle & Audit | **SKIPPED — not required** | Instructor has not asked for it (student confirmed 2026-11-28); excluded from submission |

## Overall

- Labs 01–13: code complete and verified wherever this sandbox can execute (141 passed, 4 UI skips).
- Generated evidence images are committed in `screenshots/` (real pytest/coverage/git output,
  clearly labelled "GENERATED evidence") + `scripts/generate_evidence_images.py`.
- Manual steps left to you (≈30–45 min): branch protection, merge-method toggle, Project board,
  SonarCloud import + before/after screenshots, the 5-minute Selenium run on your machine, and the
  authenticated-page captures listed in `docs/SCREENSHOTS.md`.

