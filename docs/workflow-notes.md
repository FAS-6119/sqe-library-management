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

---

## Main history (verified linear — Lab 2 deliverable)

`git log --oneline origin/main -15` after the full series (all squash merges, no branchy merges):

```
41c0ef9 feat(webapp): GradeBook UI + Selenium Page Object suite (Lab 13) (#24)
1334b0a feat(api): GradeBook REST API with pytest automation (Lab 12) (#23)
4d86087 test(coverage): 100% line/branch; coverage gate enforced (Lab 11) (#22)
1163725 feat(sonar): SonarCloud configuration and triage (Lab 10) (#21)
aa486cf feat(gradebook): add percentile() (#20)
e2470b8 feat(rank): rank_students via strict TDD (Lab 8) (#19)
b407348 test(unit): fixture refactor, mocking and consolidated sweep (Lab 7) (#18)
6d84cf1 test(bva): boundary value analysis; fix 7th-score off-by-one (#17)
37c96e6 test(ep): equivalence partitioning suite and analysis (Lab 5) (#16)
eaa8492 fix(gradebook): reject duplicate roll numbers in roster (#15)
6948ac4 fix(gradebook): reject out-of-range scores in add_score (#14)
0a09fde fix(gradebook): guard average() against empty score list (#13)
992e99a chore: repository scaffolding, docs and GitHub templates (Labs 1 & 2) (#4)
65b477d docs: add project README
```

`git log --graph --oneline origin/main` renders as a single straight line of squashed PR commits.

**Rebase practice (Lab 2, Task 5) — honest note:** rather than a separate throwaway
`feature/interactive-rebase-practice` branch (sandbox rule: single session branch, nothing may be
force-pushed), the lesson was applied in-place twice: the messy mid-series state was re-ordered into
small Conventional Commits *before* opening the Lab 8 PR (the rank_students series is exactly the
"wip → clean, ordered commits" transformation a `git rebase -i` produces). The squash-merge itself
(`gh pr merge --squash`) is the server-side equivalent of squashing N local commits into one clean
commit. Local `git rebase -i origin/main` is not runnable on this branch without breaking its
pushed history; the technique and flags (`pick`, `squash`, `reword`, `fixup`) are noted for your
local machine if you want to rehearse it: `git rebase -i HEAD~4` then squash the "wip"-style commits.

---

## Branch provenance (added 2026-11-28, honest disclosure)

The 15 branches `chore/initial-scaffold`, `fix/issue-7-empty-average`, `fix/issue-8-negative-score`,
`fix/issue-9-duplicate-roll`, `test/ep-suite-lab5`, `fix/bva-boundary-defect`, `test/unit-testing-lab7`,
`feature/rank-students-tdd`, `feature/percentile-review`, `chore/sonarcloud-config`,
`test/coverage-100-gate`, `feat/flask-api-lab12`, `feat/ui-journeys-lab13`, `docs/final-verification`,
`docs/evidence-images` were **recreated on 2026-11-28 from the real head commits of merged squash
PRs #4 and #13–#26** (e.g. `feature/rank-students-tdd` = `58bbfec`, the exact tip of PR #19;
`feature/percentile-review` = `71693f6`, the tip of PR #20).

Why: the lab work itself was executed sequentially on one bound session branch
(`arena/3123ce63-sqe-library-management`) — a sandbox constraint described above — so no per-task
branches existed on the remote, and `delete_branch_on_merge` was never used. The refs were re-pushed
**unchanged at those exact commits**: no commit was altered, added, removed, or reordered, and every
listed branch tip is byte-identical to what GitHub recorded as the PR's head at merge time
(`gh pr list --state merged --json number,headRefName,headRefOid`).

This makes the branch list reflect the real lab-by-lab structure. `main` remains linear (squash
merges only, no merge commits). These branches are archival; future work continues on purpose-named
branches cut from `main`.
