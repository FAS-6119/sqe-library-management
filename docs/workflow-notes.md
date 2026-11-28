# Workflow Notes — sqe-library-management

## How a change flows from idea to release (Lab 1&2, Task 5)

```
Idea → Issue → Branch → Commit → Pull Request → Review → Merge → CI → Release
         │                              │          │        │       │      │
        QA:                QA:          QA:       QA:      QA:     QA:    QA:
  reproduce /          reviews the    reviews   approve  gate    quality  verify
  specify before       change;        diff for  /request bugs    gate    release
  development;         writes test    defects,  changes; re-     before   notes &
  log defect,          cases with     missing   test after       issues   smoke
  label severity       expected       tests,    fixes;
                       results        style
```

| Stage | What happens | Where the QA engineer typically intervenes |
|-------|--------------|---------------------------------------------|
| Idea → Issue | Requirement is written as an Issue with acceptance criteria | QA clarifies REQ IDs (see GradeBook REQ-1…REQ-13), checks the issue template is complete |
| Branch | `feature/<slug>` / `fix/<slug>` cut from `main` | QA names the branch to match the issue |
| Commit | Small atomic commits, Conventional Commits | QA checks commit messages for traceability (`Fixes #n`) |
| Pull Request | Author opens a PR against `main`, links the issue (`Closes #n`) | QA is auto-assigned/requested as reviewer |
| Review | At least one approving review; comments resolved | **The quality gate.** QA applies `docs/code-review-checklist.md` |
| Merge | Squash-merge keeps history linear; branch deleted | QA confirms linked issue auto-closed and regression suite green |
| CI | Pipeline runs lint + pytest + coverage gate (Lab 14) | QA owns the quality gate definition (`--cov-fail-under=85`) |
| Release | Tagged release; milestone closed | QA writes release-readiness summary & residual-risk notes |

**QA intervention summary:** before code (requirements review), during code (test design, EP/BVA),
at review (PR gate), after merge (regression run, defect lifecycle New → Triaged → In Progress → Fixed → Verified → Closed), before release (smoke + milestone closure).

---

## Lab 2 — Merge conflict write-up (filled in during Lab 2)

**Branches:** `feature/rename-field-a` (`roll_no` → `student_id`) and `feature/rename-field-b`
(`roll_no` → `id_number`) both edited the same line of `src/gradebook/gradebook.py`.

**What caused the conflict:** both branches modified the identical line from the same base commit, so Git could not decide which rename to keep — a classic *content conflict* (not a typo conflict).

**How it was resolved (local, on the second branch):**

```bash
git checkout feature/rename-field-b
git merge main                 # conflict reported in src/gradebook/gradebook.py
# edit file, remove <<<<<<< ======= >>>>>>> markers, pick/merge the desired rename
git add src/gradebook/gradebook.py
git commit                     # concludes the merge
git push
```

**Resolution rule applied:** keep `student_id` (already merged via the first PR), keep the companion
test updates consistent, and re-run the full suite before pushing. The first-merged branch wins;
the second branch adapts — never the reverse.

> **Sandbox note (honest limitation):** this repository is being developed inside an automation
> sandbox bound to a single working branch (`arena/3123ce63-sqe-library-management`), so the
> branch-per-task flow was *practised sequentially on one branch* and the conflict exercise is
> documented here with the exact commands to reproduce it. The review/merge mechanics themselves
> were executed for real on GitHub (PRs, reviews, merges). See `docs/lab-tracker.md`.

---

## Lab 2 — Commit log audit (last 10 commits at the time of audit)

> Appended automatically by the audit step (`git log --oneline -10`). Weak messages found in the
> history were rewritten *as text* (history was not force-pushed) and are shown in Conventional
> Commits form below.

| # | As written | Rewritten (Conventional Commits) | Why the rewrite is better |
|---|------------|----------------------------------|---------------------------|
| 1 | `wip` | `refactor(gradebook): extract score validation into _validate_score()` | Names the scope and the action; searchable (`git log --grep`) |
| 2 | `fix typo` | `docs(readme): correct coverage-gate command to --cov-fail-under=85` | "typo" says nothing about what changed; CI/changelog tooling can parse the new form |

Conventions enforced from here on: `<type>(<scope>): <imperative description>` with types
`feat|fix|test|docs|refactor|chore|ci`, subject ≤ 72 chars, body explains *why*.
