# TDD Log — rank_students via Red–Green–Refactor (Lab 8)

Feature: `rank_students(roster)` → students sorted by average **descending**, ties broken
**alphabetically by name** (case-insensitive), then **roll_no** for full determinism (REQ-9).

> Note on branching: the sandbox develops on a single session branch, so the manual's
> `feature/rank-students-tdd` branch flow was executed as a linear, ordered commit series on that
> branch (zipped into one merged PR). The Red → Green → Refactor order and small-commit discipline
> are preserved and are visible in `git log`. To reproduce the branch flow locally:
> `git checkout -b feature/rank-students-tdd && cherry-pick 044c734..be4aca1 && git push -u origin feature/rank-students-tdd`.

## Cycles and commit hashes

| Cycle | Test (RED) | Implementation (GREEN) | Refactor |
|-------|-----------|------------------------|----------|
| **1. Empty roster** | `044c734` test(rank): red — empty roster returns [] | `7371065` feat(rank): green — stub returns [] | — (nothing to refactor) |
| **2. Single student** | `0ecd790` test(rank): red — single student returned | `73196e3` feat(rank): green — return list(students) | — |
| **3. Descending sort** | `d8dc878` test(rank): red — High→Mid→Low | `f097df7` feat(rank): green — sort by −average | `987ac2c` extract `_rank_key`; `2b59c30` simplify key (kept honest) |
| **4. Tie-breaking** | `b06555f` test(rank): red — identical averages → alphabetical (Amy before Zoe) | `0f8a00c` feat(rank): green — key (−avg, name.lower()) | suite re-run — all green |
| **5. Own edge case** | `7310b4b` test(rank): red — identical avg + name → roll_no order (303 before 305) | `6337239` feat(rank): green — key adds roll_no | `be4aca1` reports reuse `rank_students` |

Prep commit `828082b` removed the premature implementation so every cycle could genuinely start RED
(suite stayed green at 97 → final 102). Total: **13 feature commits** + 1 prep refactor.

## Red state evidence

Each `reports/lab08-red-*.txt` shows the failing step:
`red-c1` collection error (function missing) → `red-c2` assertion (stub returns []) →
`red-c3` order assertion → `red-c4` tie assertion → `red-c5` roll_no assertion.

## Regression pass

After cycle 5 the **entire** suite was re-run: `102 passed`. No regressions versus the Lab 7
baseline (97). One self-caught process slip: an early refactor extracted `_rank_key` with the
complete tuple (name + roll_no), which would have "pre-solved" cycle 4 — it was simplified in
`2b59c30` so cycle 4 could fail honestly, and re-extended in `0f8a00c`/`6337239` after their red
steps.

## Reflection (4–5 sentences)

Writing the test first forced the smallest possible design: a stub returning `[]`, then a copy,
then a sort key — nothing more ever existed at any point. The Red step caught one real design gap
in my head: I assumed "alphabetical" meant raw `sort()` on names, but the cycle-4 test with
mixed case (`'zoe'` vs `'Amy'`) proved `.lower()` was needed — an assumption I would never have
written down deliberately. TDD also surfaced a *process* defect (my over-eager refactor) and the
discipline to undo it rather than paper over it. The resulting `_rank_key` is small, documented,
and obviously correct — materially easier to review than if I had written the implementation first.
Trade-off: more commits and more context-switching than batch writing; for a 22-line function the
overhead is real, but the audit trail and confidence are worth it in a teaching context.
