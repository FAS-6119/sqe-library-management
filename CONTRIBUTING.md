# Contributing — sqe-library-management

## Branching Strategy

This project uses a lightweight, trunk-based feature-branch workflow. `main` is always kept releasable; every change starts on a short-lived branch named after its purpose — `feature/<slug>` for new work, `fix/<slug>` for defects, `docs/<slug>` for documentation. Branches are kept small (days, not weeks), rebased or merged promptly, and deleted after merge. Commits follow Conventional Commits (`feat(scope): ...`, `fix(scope): ...`, `test(...)`, `docs(...)`, `chore(...)`) so history is machine-readable and traceable to issues. All merges to `main` happen through Pull Requests that reference their issue (`Fixes #<n>`), require review, and squash-merge to keep history linear. Branch protection on `main` requires a pull request and one approving review before merge (status checks to be populated by the CI lab).

## Commit Message Format

```
<type>(<scope>): <imperative description>

type ∈ feat | fix | test | docs | refactor | chore | ci
```

Examples: `feat(gradebook): add Student.average() method` · `fix(api): return 404 for unknown roll number` · `test(bva): add boundary cases for letter_grade cut-offs`

## Pull Request Checklist

See `.github/pull_request_template.md`. Every PR must: link its issue, keep scope atomic, add/update tests, update docs, and pass the test suite (`pytest`) and the coverage gate before merge.

## Code Style

- Python 3.10+, 4-space indent, meaningful names, type hints where helpful.
- No bare `except:` — catch specific exceptions and raise domain errors (e.g. `GradeBookIOError`).
- Magic numbers are named constants (e.g. `GRADE_A_CUTOFF`).
