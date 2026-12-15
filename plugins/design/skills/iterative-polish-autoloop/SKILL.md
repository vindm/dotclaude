---
name: iterative-polish-autoloop
description: "Use when the user requests iterative UI/UX polish of a flow with a reproducible fixture and capture path, within an agreed quality target and budget."
---

# Iterative polish

Improve a flow against the project’s stated quality target, preserving behavior
and verifying the user-visible result. Derive the fixture reset, capture harness,
report location, target device/server and required checks from this project.
Confirm a hard iteration/time budget and the write boundaries. A fixture reset
must be authorized and isolated from live or frozen data.

## Baseline

Capture the requested flow and meaningful states on the expected target. Record
source revision, fixture and coverage. Inspect rendered composition and interaction;
use an independent reviewer when requested or warranted and available. Establish
what evidence will support completion. Report missing evidence instead of grading
an unseen surface. Run backend probes when visible claims depend on persisted data.

## Iterate within the affected boundary

1. Select the next justified fix from observed defects and user impact. A causal
   experiment changes one thing; compatible fixes sharing a verification boundary
   may be grouped. Name the bundle and why the checks cover it.
2. Apply within the agreed scope. Run relevant lint/type/tests and capture the
   changed states plus the regression boundary. Reset the fixture when it is needed
   to reproduce those states; verify target identity before trusting captures.
3. Inspect composition (duplication, missing context, tone, hierarchy, residue),
   actual handlers and data claims affected by the change. Grade against the
   project’s standard; a generic letter grade alone is not evidence.
4. Record the fix, files, captures, checks, remaining gaps and next justified step.
   Reuse a current map or capture only while its source/fixture and relevant behavior
   remain unchanged. Follow project commit/delivery rules for coherent changes.

Run a complete flow regression before claiming completion, and earlier whenever
changes can affect the whole flow. Unrelated successful checks need not be rerun
on every small edit. If a reviewer is unavailable, disclose that the review was
inline rather than silently implying independence.

## Counts and backend truth

A count must state what it measures. “Selected files: 2/2 processed; all files: 2/8”
can truthfully distinguish stage completion from overall completion. “All done”
after only 2 of 8 misleads if the scope is not explicit. Compare UI meaning with
actual persisted coverage, not just a job’s success flag. Surface blocked or partial
work when users would otherwise infer global success; use the project’s own tokens
and vocabulary rather than imposing a fixed color or status schema.

For data-dependent defects trace producer → job → persisted effect → cache → view.
Check silent-success, stuck queues, overlapping writes, missing invalidation and
wrong-device captures when relevant. Confirm a specific cause with source/evidence
before fixing it. A static layout need not acquire a backend probe pipeline.

## Stop and report honestly

Stop when the agreed quality target and required checks are met, the hard budget
is reached, a blocking unsafe condition occurs, or the user cancels. Respond to an
immediate stop promptly; do not finish a whole iteration first. Other user messages
steer the current work unless they replace or cancel it.

After repeated no-improvement rounds, diagnose the plateau and identify a justified
next action. If none remains within scope/budget, stop with evidence and the
remaining issue; do not invent edits to keep the loop alive. Architectural changes,
new dependencies, migrations or expanded write scope need the corresponding project
process and authorization, not an automatic escalation or an unowned parked list.

Report completion separately from budget exhaustion or blocked verification.
Include measured coverage and remaining defects, not a claim of “award-quality”
unsupported by the project’s acceptance criteria.
