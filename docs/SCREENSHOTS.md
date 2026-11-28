# Screenshots & Evidence Runbook

Most execution evidence is captured as text (pytest output, curl logs, coverage reports) inside
`reports/` and `docs/`. **UI evidence must be captured manually** in a browser because it depends on
your GitHub/SonarCloud session. Save each screenshot into `screenshots/` with the exact filename below.

| # | Lab | What to capture | Suggested filename |
|---|-----|-----------------|--------------------|
| 1 | Lab 01 | New Issue picker showing the two custom templates (bug_report / feature_request) | `lab01-templates-picker.png` |
| 2 | Labs 1&2 | Branch protection rule (Settings → Branches → main): PR required + 1 approval | `lab1-2-branch-protection.png` |
| 3 | Labs 1&2 | Project board `SQE Lab Board` with the issues as cards | `lab1-2-project-board.png` |
| 4 | Lab 03 | Five defect issues list with labels + `v0.2 — Grade Statistics` milestone | `lab03-issues.png` |
| 5 | Lab 03 | One auto-close event on an issue timeline after its PR merged | `lab03-autoclose.png` |
| 6 | Lab 03 | Milestone progress bar (3/5 closed) with the release-readiness summary | `lab03-milestone.png` |
| 7 | Lab 08 | PR `feature → main` for `rank_students` with Red/Green/Refactor commit list | `lab08-tdd-pr.png` |
| 8 | Lab 09 | PR showing 6+ inline comments, 1 suggestion block, Request changes → later fixes | `lab09-review.png` |
| 9 | Lab 10 | SonarCloud Dashboard *before* (issues open) | `lab10-sonar-before.png` |
| 10 | Lab 10 | SonarCloud Dashboard *after* — Quality Gate = Passed | `lab10-sonar-after.png` |
| 11 | Lab 11 | `htmlcov/index.html` summary table (per-file coverage) | `lab11-coverage-html.png` |
| 12 | Lab 12 | `mvn` n/a — curl session or Postman showing the 5 endpoints (optional; text evidence provided) | `lab12-api.png` |
| 13 | Lab 13 | Headless pytest run for UI journeys (from your machine) | `lab13-selenium.png` |

## How to take them

1. Open the page in your browser.
2. Windows: `Win + Shift + S` · macOS: `Cmd + Shift + 4` · Linux: Screenshot tool.
3. Save into `screenshots/` in this repository with the filename above, then `git add screenshots && git commit -m "docs(screenshots): add lab evidence" && git push`.

## Environment note

The automation sandbox used for the code work has **no GUI browser**, so screenshots marked
manual cannot be self-generated. Everything that can be executed headlessly was executed and its
output is committed as text evidence.
