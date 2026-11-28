# Software Test Plan — GradeBook (IEEE 829-style)

Project: **sqe-library-management / GradeBook** · Version: 0.1.0 · Date: 2026-11-28 · Author: FAS-6119 (SQE Lab)

## 1. Introduction

This plan defines the scope, approach, resources and schedule for testing GradeBook — the student
grade management system used across the SQE lab series. It covers the Python library
(`src/gradebook`), the Flask REST API (Lab 12) and the web UI (Lab 13). The purpose is to give the
development team and the instructor a single reference for *what* will be tested, *how*, and *when
we are done*. Requirement IDs (REQ-1…REQ-13) come from the GradeBook Requirements Specification
(principally Lab 3, pp. 8–10).

## 2. Test Items

- `src/gradebook/gradebook.py` — domain library (Student, Roster, letter_grade, validate_name, rank_students, percentile, reports, persistence)
- `src/api/app.py` — REST API (Lab 12): create/get student, add score, get average, list students
- `src/webapp/` — minimal web front-end (Lab 13)
- Test assets: `tests/` (pytest), this plan, `docs/test-cases.md`, `docs/rtm.md`

## 3. Features to be Tested

- Score recording & validation (REQ-3, REQ-4, REQ-5) and name validation (REQ-2)
- Duplicate roll-number rejection (REQ-1); registration lifecycle (`register` → `add_score` → finalise)
- Average computation (REQ-6), letter-grade mapping (REQ-7), class average (REQ-8)
- Ranking and percentile (REQ-9, REQ-13), reports (REQ-13)
- Persistence round-trip and IO failure handling (`save_to_file` / `load_from_file`, `GradeBookIOError`)
- REST API contract (REQ-10, REQ-11) and UI journeys (REQ-12) in their labs

## 4. Features NOT to be Tested

- **Performance/load testing** — out of scope for the library phase; NFR "API ≤ 500 ms" is verified informally in Lab 12 via a <1000 ms timing assertion instead (generous bound for shared machines).
- **Security & authentication** — explicitly out of scope for the case study (requirements §2: auth is out of scope).
- **Multi-class/semester data model, attendance, notifications** — out of scope per the specification.
- **Library internals of Flask/pytest themselves** — third-party code is trusted.
- **The text-report decimal truncation in `generate_class_report()`** — known, documented, wontfix for this sprint (issue #10); the UI formats floats live.

Justification for the UI exclusion at this phase: this document originally targeted the *library*
boundary — the UI is a thin consumer of the API and is tested end-to-end in Lab 13 rather than
unit-tested here.

## 5. Approach

- **Unit testing** (Lab 7): pytest, fixtures, arrange-act-assert; mocking of `open()` for IO isolation.
- **Black-box design** (Labs 5–6): Equivalence Partitioning and Boundary Value Analysis for score/name/count domains.
- **Test-Driven Development** (Lab 8): Red–Green–Refactor for `rank_students`.
- **Coverage** (Lab 11): branch coverage, gate `--cov-fail-under=85`.
- **API testing** (Lab 12): pytest + Flask test client; status/schema/content assertion layers.
- **UI testing** (Lab 13): Selenium Page Object Model, headless Chrome, explicit waits.
- **Static analysis** (Lab 10): SonarCloud quality gate on `main`.

## 6. Pass/Fail Criteria

Testing is **done** when:

1. ≥ 95% of planned test cases execute and **pass** (any fail requires a linked issue and disposition);
2. **zero Critical/High defects** remain open (all P1 issues closed or explicitly deferred with sign-off);
3. branch coverage of `src/gradebook` and `src/api` ≥ 85% (enforced by `pytest.ini`);
4. full suite green on a clean checkout (`pip install -r requirements-dev.txt && pytest`).

A test **fails** when expected ≠ actual; a test is **blocked** when the environment cannot execute it
(e.g. no browser for Selenium — see Lab 13); blocked tests do not count as passes.

## 7. Test Deliverables

`docs/test-plan.md`, `docs/test-cases.md` (with manual execution results), `docs/rtm.md`,
pytest suite with reports, coverage HTML (`htmlcov/`), and linked defect issues in GitHub.

## 8. Environmental Needs

- Python 3.10+ (developed on 3.11.2), pytest, pytest-mock, pytest-cov
- Flask 3.x, Requests; Selenium 4 + Chrome/Firefox for Lab 13 (manual environment)
- Linux sandbox for automation; Windows/macOS acceptable (manual steps flagged)

## 9. Schedule

| Phase | Task | Duration |
|-------|------|----------|
| Lab 4 | Plan, cases, RTM, manual execution pass | 3.0 h |
| Lab 5 | Equivalence Partitioning tests | 2.5 h |
| Lab 6 | Boundary Value Analysis | 2.5 h |
| Lab 7 | Unit suite hardening (fixtures/mocks) | 3.0 h |
| Lab 8 | TDD for ranking | 3.0 h |
| Lab 11 | Coverage closure + gate | 2.5 h |
| Lab 12 | API test automation | 3.0 h |
| Lab 13 | UI journeys | 3.0 h |

## 10. Risks & Mitigation

| Risk | Mitigation |
|------|------------|
| Environment lacks a browser for Selenium | Implement suite; document manual execution steps; mark blocked (not passed) in the tracker |
| GitHub/SonarCloud admin operations blocked by token scopes | Manual runbook for the owner (`docs/SCREENSHOTS.md`); all code-side work automated |
| Deliberate defects masked by weak tests | EP+BVA suites assert exact values and boundaries; coverage gate + review |
| Manual says "1–6 scores", REQ-5 says 0–6 | Both rules implemented distinctly (`register` 0–6 lifecycle vs `add_student` 1–6 finalisation) and documented |
| Float rounding surprises (e.g. `round(85.5)` → banker's rounding) | Internal values kept as exact floats; tests use `pytest.approx` |

## 11. Assumptions

- Single class roster; no concurrent edits (per case study §7); scores are whole or one decimal in practice; interpreter float semantics IEEE-754.
