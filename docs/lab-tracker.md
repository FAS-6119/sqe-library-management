# Master Progress Tracker — SQE Lab Series

Legend: NOT STARTED → ANALYZED → IN PROGRESS → IMPLEMENTED → TESTED → DOCUMENTED → VERIFIED → READY FOR SUBMISSION

| Lab | Title | Status | Evidence / Notes |
|-----|-------|--------|------------------|
| Lab 01 | GitHub Repository & SQE Project Setup (sqe-library-management page) | VERIFIED | Issues #1–#3 exist (library backlog); labels created (bug, enhancement, testing, documentation, high-priority, quality + severity/priority/type/status sets); `docs/SCREENSHOTS.md` runbook |
| Labs 1&2 | Repo Setup: branch protection, templates, CONTRIBUTING, Project board | IN PROGRESS → verify | Files committed (PR #1). **Branch protection + merge-commit toggle need your browser** (token lacks admin scope). Project board creation needs browser. |
| Lab 02 | Branching, Commits, PRs, conflicts, rebase | IN PROGRESS → verify | Sequential PR flow on session branch; conflict documented in `docs/workflow-notes.md` |
| Lab 03 | GitHub Issues as Defect Management | IN PROGRESS | 5 defects filed, triage-log, 3 fix PRs, milestone `v0.2 — Grade Statistics` (#1) |
| Lab 03 (ref) | GradeBook Requirements Specification | VERIFIED | Requirement IDs REQ-1…REQ-13 used in RTM/tests |
| Lab 04 | Test Planning & Test Cases (IEEE 829) | IN PROGRESS | `docs/test-plan.md`, `docs/test-cases.md`, `docs/rtm.md` |
| Lab 05 | Equivalence Partitioning | IN PROGRESS | `docs/ep-analysis.md`; tests/test_letter_grade.py, test_roster.py, test_validate_name.py |
| Lab 06 | Boundary Value Analysis | IN PROGRESS | `docs/bva-analysis.md`; tests/test_letter_grade_bva.py |
| Lab 07 | Unit Testing (fixtures, mocks) | IN PROGRESS | `pytest.ini`, `docs/unit-testing-notes.md` |
| Lab 08 | Test-Driven Development | IN PROGRESS | `docs/tdd-log.md`; `feature` flow on session branch → merged PR |
| Lab 09 | Code Review via PRs | IN PROGRESS | `docs/code-review-checklist.md`; flawed-percentile PR reviewed on GitHub |
| Lab 10 | Static Analysis (SonarCloud) | IN PROGRESS (manual step) | `sonar-project.properties`, `docs/sonar-findings.md`; SonarCloud import = browser step |
| Lab 11 | Automated Test Coverage | IN PROGRESS | `docs/coverage-notes.md`; gate `--cov-fail-under=85` |
| Lab 12 | API Testing (Flask) | IN PROGRESS | `src/api/app.py`, `tests/test_api_*.py`, `docs/api-exploration.md` (real curl evidence) |
| Lab 13 | Selenium UI Testing | IN PROGRESS (needs local browser) | `src/webapp/`, `pages/student_page.py`, `tests/test_ui_journeys.py`, `docs/selenium-notes.md` |
| Lab 14 | CI/CD (GitHub Actions) | NOT PROVIDED | Referenced by manuals; not part of provided materials |
| Lab 15 | Defect Lifecycle & Audit | NOT PROVIDED | Referenced by manuals; not part of provided materials |

## Environment

- Sandbox: Python 3.11.2, Node 22, pip egress to PyPI OK; **no Java/Maven** (Java Lab 12 track not used); **no GUI browser** (Lab 13 execution is a manual step); `gh` token has issues/pulls scope but **not admin/project scopes**.
- GitHub repo: `FAS-6119/sqe-library-management` (public), default branch `main`.
- Working branch: `arena/3123ce63-sqe-library-management`; all work lands here, merges to `main` via PRs.

## Pending manual actions (yours)

1. Branch protection on `main` (Settings → Branches): require PR, 1 approving review, empty required checks — screenshot.
2. Repo Settings → General: disable *Allow merge commits*, keep *Allow squash merging* — Lab 1&2 Task 3.
3. Create GitHub Project **SQE Lab Board** (Board view) with columns Backlog / In Progress / In Review / Done; add Issues #1–#3 (+ any defect issues) — screenshot.
4. SonarCloud: import the repo at sonarcloud.io with Automatic Analysis; capture before/after Quality Gate — screenshots.
5. Any UI screenshots from the runbook (`docs/SCREENSHOTS.md`).
6. Lab 13: run the Selenium suite on your machine (needs Chrome/Firefox): `pytest tests/test_ui_journeys.py -v`.
