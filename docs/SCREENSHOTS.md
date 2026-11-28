# Screenshots & Evidence — sqe-library-management

Two kinds of evidence exist in this repository:

1. **Generated evidence (done, in `screenshots/`)** — faithful renderings of real command output
   (pytest, coverage, git log) and a matplotlib workflow diagram. Each is footered "GENERATED
   evidence — not a browser screenshot" and reproducible via
   `python3 scripts/generate_evidence_images.py`. These are honest artifacts; they are *not*
   pictures of GitHub pages.
2. **Browser captures (yours to take)** — anything showing an authenticated GitHub/SonarCloud page.
   The build sandbox has no browser and the GitHub/SonarCloud tokens lack the required scopes, so
   these cannot be manufactured here and must be captured from your signed-in browser.

## 1. Generated evidence (committed)

| File | Shows | Source (regenerate from) |
|------|-------|--------------------------|
| `screenshots/lab04-manual-execution.png` | 14 test cases run, 10 PASS / 4 FAIL pre-fix | `reports/lab04-manual-execution.txt` |
| `screenshots/lab06-bva-before-after.png` | BVA catches #12 (1 fail) → fix → 78 passed | `reports/lab06-*.txt` |
| `screenshots/lab07-suite.png` | Verbose pytest run (97 passed at Lab 7) | `reports/lab07-pytest-verbose.txt` |
| `screenshots/lab09-review-outcome.png` | PR #20 review fix commit + suite green | git history |
| `screenshots/lab11-coverage-after.png` | 100% line / 100% branch, 118 passed | `reports/lab11-coverage-after.txt` |
| `screenshots/lab11-gate-check-fail.png` | Gate exits 1 at 71.63% coverage | `reports/lab11-gate-check-fail.txt` |
| `screenshots/main-linear-history.png` | `git log --graph` — linear squash-merge main | live git output |
| `screenshots/workflow-idea-to-release.png` | Idea → Release flow with QA intervention points | generated diagram (matplotlib) |

## 2. Browser captures still required from you (authenticated pages)

Save each into `screenshots/` with exactly these filenames, then commit & push:

| # | Lab | What to capture | Filename |
|---|-----|-----------------|----------|
| 1 | Lab 01 | New Issue picker showing both custom templates | `lab01-templates-picker.png` |
| 2 | Labs 1&2 | Branch protection rule on `main` (require PR + 1 approval, empty checks) | `lab1-2-branch-protection.png` |
| 3 | Labs 1&2 | Repo Settings → General with **Allow squash merging** only | `lab1-2-merge-settings.png` |
| 4 | Labs 1&2 | Project board `SQE Lab Board` with issues as cards | `lab1-2-project-board.png` |
| 5 | Lab 03 | Milestone `v0.2 — Grade Statistics` — 100% progress + readiness summary | `lab03-milestone.png` |
| 6 | Lab 03 | One auto-close event on an issue timeline (e.g. issue #7 ← PR #13) | `lab03-autoclose.png` |
| 7 | Lab 08 | (optional) PR #19 files/commits page | `lab08-tdd-pr.png` |
| 8 | Lab 09 | PR #20 review conversation (Request → fixes, resolved threads) | `lab09-review.png` |
| 9 | Lab 10 | SonarCloud dashboard BEFORE import/fix | `lab10-sonar-before.png` |
| 10 | Lab 10 | SonarCloud dashboard AFTER — Quality Gate **Passed** | `lab10-sonar-after.png` |
| 11 | Lab 11 | `htmlcov/index.html` summary table (open locally after `pytest`) | `lab11-coverage-html.png` |
| 12 | Lab 13 | Terminal after `python3 -m pytest tests/test_ui_journeys.py -v` → 4 passed | `lab13-selenium.png` |

### How to take and add them

```bash
# Windows: Win+Shift+S · macOS: Cmd+Shift+4 · Linux: Screenshot tool
git pull
# ... save captures into screenshots/ with the names above ...
git add screenshots/
git commit -m "docs(screenshots): add authenticated-page evidence"
git push origin arena/3123ce63-sqe-library-management
gh pr create --base main --head arena/3123ce63-sqe-library-management \
  --title "docs(screenshots): add browser evidence" --body "Adds screenshots/ captures per docs/SCREENSHOTS.md"
```

> Everything that could be executed was executed and is committed. The items above are the ones
> that physically require your signed-in browser — no tool can reach inside it.
