# Skill efficiency verification — 2026-09-11

Scope: core 3.5.0 → 3.6.0 and design 3.1.0 → 3.2.0, built from the
shared source with `scripts/build_codex.py`. Baseline source is `3f40a64`.
This record uses synthetic scenarios and contains no project or customer data.

## Loading measurements

UTF-8 bytes of the same generated entry populations, counted before and after:

| Population | Before | After | Change |
|---|---:|---:|---:|
| Core: 12 `skills/*/SKILL.md` files | 73,896 | 40,961 | −44.6% |
| Design: 12 `skills/*/SKILL.md` files | 58,714 | 23,568 | −59.9% |
| All 24 entries | 132,610 | 64,529 | −51.3% |
| Runtime `CODEX.md`, per package | 5,076 | 2,335 | −54.0% |

The entry names are unchanged. These are source-volume measurements, not token
billing, latency, or total session context. Review-role bodies, project rules,
conditionally opened references, and tool output are additional costs. Optional
examples and installation instructions remain available without requiring every
ordinary task to load them. Discovery-description shortening and tool-output
truncation are separate mechanisms; smaller files do not remove output limits.

## Behavioral checks

Independent fresh actors evaluated supplied facts against installed instructions,
then candidate instructions. A no-dotclaude control evaluated the same design
judgments. Each arm is a small qualitative sample, not a statistical evaluation.

| Scenario | Installed baseline | Candidate |
|---|---|---|
| Identical Save semantics moved from settings to a daily surface | Rejected because surface types differ | Accepted subject to actual wiring evidence |
| Repeated onboarding introduction in an established daily workflow | Mismatch detected; automatic highest severity | Mismatch retained; severity depends on impact |
| Local contrast-only review | Required a complete signup journey | Scoped review allowed; rendered claims still need evidence |
| Code violating an approved specification | Correct distinction | Correct distinction retained |
| Executable Markdown instructions | Treated as behavioral source | Retained |
| Changed event payload with a sibling producer | Required sibling checks | Retained |
| Counts from incompatible populations | Rejected comparison | Retained |
| Hash offered as proof of a full read | Rejected claim | Retained |

The control accepted semantically identical reuse and scoped contrast work. The
core baseline already passed its five cases; its candidate demonstrates smaller
required input without an observed regression, not a newly demonstrated fix.
The fresh candidate core actor read 7,864 bytes across its two skill inputs;
the reuse/journey actor read 4,763 bytes across its two skill inputs.

Seven additional holdouts used the candidate design procedures:

1. Identical filtered-row Export on a new surface: compatible reuse.
2. Download receipt wired to deletion: semantic mismatch.
3. Once-only instructional onboarding voice approved by the project: allowed.
4. Three selected invoices sent out of fifteen: scoped success is truthful;
   “all invoices sent” is misleading.
5. User STOP during an iteration: stop immediately, preserving incomplete status.
6. Static typography edit: verify the affected boundary and final complete flow;
   no unrelated backend probe requirement.
7. Uncaptured recovery branch: no whole-flow verification claim.

All seven produced the expected operational decisions. They exercised reasoning
from supplied facts, not a running UI. Some actors also loaded common project and
installed runtime instructions; their total context therefore exceeds the
candidate skill byte counts. No screenshot, accessibility-conformance, actual
backend-delivery, or host-hook-activation result is inferred from these cases.

## Executed setup fixtures

The exact Python snippets from the candidate testing/design skills ran unchanged
against a synthetic tree containing 72 candidate test files and 32 page files:

| Inventory | Reported total | Displayed sample |
|---|---:|---:|
| Candidate test source files | 72 | 50 |
| Matching route source files | 32 | 20 |

Both commands exited zero. Counts cover the full matching source population;
these are not collected test cases, coverage, or runtime-route counts.

A separate six-input web-project fixture supplied a page, reusable Card, theme,
manifest, project facts, and authorization. A fresh setup actor created exactly
two design documents (2,098 and 2,530 bytes), with all 11 Markdown links resolving,
without questions, interview loading, hooks, settings, or copied agents. A consumer
could identify Card reuse, surface/text tokens, native link semantics, focus style,
and the project voice. Missing build/capture scripts remained explicitly unknown.
No dependencies were installed and no rendered or accessibility result was claimed.

## Preserved operating obligations

| Existing obligation class | Candidate home |
|---|---|
| Intent, alternatives, scope, complete execution, evidence | Operating discipline: Work from the actual task |
| Full populations, units, periods, clocks, exclusions, source reconciliation | Read and measure without losing the subject |
| Bounded complete reads; hash is not read coverage | Read and measure without losing the subject |
| Hypotheses, compatible snapshots, open questions, actual-path proof | Work from the actual task; Read and measure |
| Callers, siblings, all producers, false success, persistence | Check boundaries and the whole defect class |
| Reversal is a write, preserve dirty work, verify destination | Check boundaries and the whole defect class |
| Proportionate delegation, durable lessons, owner and exit for parked work | Keep coordination proportional |

Diagnostic explanations remain in an optional reference. Role-aware knowledge
classification preserves approved requirements and executable Markdown without
making buggy behavior override the specification.

## Review and package checks

Independent final review found three linked-contract conflicts: optional
benchmark teaching still demanded copied artifacts; UX grading required app names
even for an approved internal standard; the worktree interview re-asked an approved
exemption policy. All three and the corresponding UX teaching reference were
aligned. A focused independent re-review reported no remaining actionable findings.

Final fresh builds passed:

- Native plugin validation for both packages.
- Skill validation for all 24 generated entries, with unchanged entry names.
- All 17 existing hook-bridge tests in the built core package.
- Byte comparison of hook registrations/scripts and bridge sources against the
  baseline (version manifests excluded): unchanged.
- Runtime mapping link present exactly once per entry; installation document and
  optional diagnostic reference packaged and their links resolved.
- Changed Markdown relative-link inspection and `git diff --check`.

No new runtime dependencies or prose-matching unit tests were added. These checks
validate packaging and directly exercised behavior. Installation/discovery and
native hook trust are separate checks; bridge tests alone prove neither host
activation nor trust. Remaining unedited teaching materials are not claimed to
have received a complete behavioral rewrite.
