# SQE Library Management System

> **Software Quality Engineering (Lab) — FAS-6119 · Running coursework repository**
>
> This repository hosts the complete SQE lab-series submission. The lab manuals use a running
> case study — **GradeBook, a student grade management system** — and the implementation below
> (`src/gradebook`, `src/api`, `src/webapp`, `tests/`) is that case study, built and quality-assured
> across Labs 2–13. The repository is named `sqe-library-management` as assigned; the library domain
> issues (Book/Member/Search) are tracked here as Lab 01 deliverables and as backlog for the
> optional product vision (see Issues #1–#3).

[![CI](https://github.com/FAS-6119/sqe-library-management/actions/workflows/ci.yml/badge.svg)](https://github.com/FAS-6119/sqe-library-management/actions/workflows/ci.yml)
<!-- CI badge placeholder — wired to GitHub Actions in the CI/CD lab (Lab 14, not part of this submission). -->

## Project Description

GradeBook is a small Python library that manages a class roster, records and validates student
scores, computes averages and letter grades, ranks students, and generates class reports. It is
exposed through a REST API (Flask) and a minimal web front-end, and is quality-assured with
pytest (unit, black-box, boundary, coverage), SonarCloud static analysis, and Selenium UI tests.

## Course Information

- **Course:** Software Quality Engineering (Lab)
- **Repository:** `FAS-6119/sqe-library-management`
- **Instructor deliverable:** this GitHub repository link

## Lab Index

| Lab | Title | Status |
|-----|-------|--------|
| Lab 01 | GitHub Repository & SQE Project Setup | ✅ Done (issues, labels, templates, board — see docs/SCREENSHOTS.md) |
| Labs 1&2 | Repository Setup (branch protection, templates, CONTRIBUTING) | ✅ Done |
| Lab 02 | Git Branching, Commits & Pull Requests | ✅ Done |
| Lab 03 | GitHub Issues as a Defect-Management System | ✅ Done |
| Lab 03 (ref) | GradeBook Requirements Specification (REQ-1…REQ-13) | ✅ Referenced throughout |
| Lab 04 | Test Planning & Test Case Management (IEEE 829) | ✅ Done |
| Lab 05 | Black-Box Testing — Equivalence Partitioning | ✅ Done |
| Lab 06 | Boundary Value Analysis | ✅ Done |
| Lab 07 | Unit Testing with pytest (fixtures, mocks) | ✅ Done |
| Lab 08 | Test-Driven Development (Red–Green–Refactor) | ✅ Done |
| Lab 09 | Code Review Using GitHub Pull Requests | ✅ Done |
| Lab 10 | Static Code Analysis with SonarCloud | ⚠️ Configured — SonarCloud import is a manual step (see docs/SCREENSHOTS.md) |
| Lab 11 | Automated Test Coverage (pytest-cov, ≥85% gate) | ✅ Done |
| Lab 12 | API Testing (Flask REST API + pytest) | ✅ Done |
| Lab 13 | Selenium-Based Automated UI Testing | ⚠️ Implemented — needs a local browser to execute (see Lab 13) |

Labs 14 (CI/CD) and 15 (Defect Lifecycle) are referenced inside the manuals but were not provided by the course.

## Technologies & Tools

Python 3.10+ · pytest · pytest-mock · pytest-cov · Flask · Requests · Selenium · Git & GitHub
(Issues, PRs, Milestones, Projects) · SonarCloud · Markdown docs (IEEE 829-style)

## Repository Layout

```
sqe-library-management/
├── src/
│   ├── gradebook/          # GradeBook library: Student, Roster, letter_grade, ...
│   ├── api/                # Flask REST API (Lab 12)
│   └── webapp/             # Minimal web front-end + launcher (Lab 13)
├── pages/                  # Selenium Page Objects (Lab 13)
├── tests/                  # pytest suite (unit, EP, BVA, API, UI)
├── docs/                   # Test plan, cases, RTM, analyses, logs, notes
├── screenshots/            # Evidence of GitHub/SonarCloud/coverage activities
├── .github/                # Issue & PR templates, workflows/
├── README.md · CONTRIBUTING.md · LICENSE · .gitignore · requirements*.txt · pytest.ini
```

## Setup

```bash
git clone https://github.com/FAS-6119/sqe-library-management.git
cd sqe-library-management
python3 --version            # 3.10+
pip install -r requirements-dev.txt
```

## Running the Tests

```bash
pytest                       # full suite; enforces coverage gate (--cov-fail-under=85)
pytest -v tests/             # verbose
pytest --cov=src --cov-branch --cov-report=term-missing
pytest --cov=src --cov-branch --cov-report=html   # open htmlcov/index.html
```

## Running the API and Web UI

```bash
python src/api/app.py        # REST API on http://0.0.0.0:5000
python src/webapp/app.py     # UI + API on http://0.0.0.0:5001
```

## Documentation Map

- `docs/test-plan.md` · `docs/test-cases.md` · `docs/rtm.md` — Lab 04 (IEEE 829 + RTM)
- `docs/ep-analysis.md` · `docs/bva-analysis.md` — Labs 05–06
- `docs/unit-testing-notes.md` · `docs/tdd-log.md` — Labs 07–08
- `docs/code-review-checklist.md` · `docs/triage-log.md` — Labs 09 & 03
- `docs/sonar-findings.md` · `docs/coverage-notes.md` — Labs 10–11
- `docs/api-exploration.md` · `docs/selenium-notes.md` — Labs 12–13
- `docs/workflow-notes.md` — Labs 1&2 and 02 (branching, conflicts, commit hygiene)
- `docs/lab-tracker.md` — master progress tracker · `docs/SCREENSHOTS.md` — screenshot runbook
