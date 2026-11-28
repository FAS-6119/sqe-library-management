# Triage Log — Defect Management Sprint (Lab 3, Task 2)

Milestone: **v0.2 — Grade Statistics** (due 2026-12-12) · Issues: #7 #8 #9 #10 #11

## Fix order (highest priority first)

| Rank | Issue | Defect | Severity | Priority | Decision |
|------|-------|--------|----------|----------|----------|
| 1 | #7 | `average()` → ZeroDivisionError on empty roster | high | P1 | **Fix now** |
| 2 | #8 | `add_score()` accepts out-of-range scores | high | P1 | **Fix now** |
| 3 | #9 | Duplicate roll numbers allowed | medium | P2 | **Fix now** |
| 4 | #10 | Report truncates averages to int | low | P3 | **WONTFIX** (this sprint) |
| 5 | #11 | Identical names allowed | low | P3 | **WONTFIX** (working as specified, REQ-1) |

## Severity vs priority trade-offs (called out)

**#9 Duplicate roll numbers — severity:medium, priority:P2.** The *technical impact* alone would
suggest a medium-urgency fix: lookups return ambiguous but non-crashing results, and the data can
be repaired by hand. Business-wise, though, the roll number is the primary key of the entire system
(and of the Lab 12 REST API: `GET /students/{id}`), so ambiguous keys corrupt every downstream
guarantee. It is scheduled in this sprint (P2) rather than deferred to the backlog, but it cannot
outrank a crash (#7) or silent grade corruption (#8), both of which are P1. If the release were a
pure library without an API, I would still keep it P2 — the rationale is systemic blast radius, not
the crash factor.

**#10 Report truncation — severity:low, priority:P3.** Counter-intuitively this is *not* promoted
to P2 despite "wrong numbers on a report" sounding scary: the internal values are exact floats and
only the compact text rendering truncates, with full precision available to the Lab 13 UI. Chasing it
this sprint would gold-plate a display detail while a crash is open — the classic trap of letting
"visible wrongness" outrank "actual brokenness". Deferred to the presentation layer.

**#7 vs #8.** Both P1; order between them is arbitrary but #7 first because an exception with a
traceback is harder for a novice operator to diagnose than silently odd grades, which Lab 4's test
execution will also surface.

## Wontfix bookkeeping

Both deferred issues carry the `status:wontfix` label and a comment on the issue explaining the
decision, per the triage workflow (New → Triaged → wontfix). #11 in addition was reviewed against
the requirements baseline and is *working as specified* (REQ-1 requires roll_no uniqueness only);
if duplicate-name disambiguation is desired, it should be filed as a UX enhancement against the
Lab 13 UI, not tracked as a defect.
