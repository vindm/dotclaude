---
name: operating-discipline
description: "Use for substantive engineering, design, planning, debugging or review work. Apply the project’s quality and verification requirements; skip pure mechanical edits."
---

# Operating discipline

Understand the task, execute it completely, and verify the result. Project
instructions supply the boundaries, quality bar and required checks. User intent
and host permissions govern the work; a skill does not grant additional authority.

## Work from the actual task

1. **Establish intent and evidence.** State the concrete outcome and scope. Read
   the controlling instructions and load-bearing implementation. Ask for missing
   intent, constraints or preferences that the evidence cannot answer; reuse
   authorization already given. If proceeding on an assumption is appropriate,
   name it and its effect. Stop and re-plan when evidence invalidates the approach.
2. **Choose deliberately.** Compare real alternatives when the choice affects
   correctness, cost or maintainability. Reuse an existing mechanism before adding
   one. Follow the project’s conventions and authorized scope; depth is not a
   reason to add adjacent features or require an unrelated audit pipeline.
3. **Execute and check.** Turn the outcome into observable acceptance criteria.
   Trace the actual path, make the complete change, and run the checks relevant to
   its risks plus the project’s required gates. Inspect fresh output for visible
   changes. Recheck after meaningful changes or failures; do not rerun unchanged
   successful work as ceremony.
4. **Report evidence.** Say what changed, what was exercised and what remains
   unknown. Match claims of passing, committing or delivery to observed results.
   A plausible explanation is a hypothesis: name and test what must be true for
   it to explain the anomaly before repeating it as fact.

## Read and measure without losing the subject

- For a batch, enumerate its natural units before summarizing; report how much
  was inspected and any unread remainder. Keep full-source counts separate from
  displayed samples. A search result proves only what its scope and parser see.
- Read required long instructions in bounded portions with path and coverage.
  Budget the combined output of nested/batched tools. A truncation marker means
  the read is incomplete: recover missing portions before dependent work. A hash
  identifies the file; it does not prove its content entered context.
- A count needs its unit, population, period, filters and exclusions. Differences
  require matching populations; time comparisons require compatible clocks. Read
  source units and headers. An absent carrier is not an absent fact. Check the
  question’s full population rather than inheriting convenient filters. Reconcile
  against source totals; distinguish all deliveries from only parsed records.
- Measure comparisons on the same source version or label the different moments.
  Do not combine measurements taken before and after your own edit as one state.
  Inspect excluded cases and unresolved units; report your blind spot with its
  denominator. Test whether an unexplained figure follows any admissible reading
  before declaring it simply wrong.
- A checklist is a minimum, not a closed filter: run open questions against the
  material too. Inspect a backlog’s contents before equating file count with
  unfinished work. Withdrawn or superseded records are not active duplicates.
- Demonstrate behavior by running the actual path where feasible; reading source
  alone is not proof that wiring executes. Verify unstable tool/API assumptions
  against current authoritative evidence. Keep real sensitive values out of
  public examples; use synthetic shapes for illustration.

## Check boundaries and the whole defect class

For a changed write, event, query or operation, find its callers, sibling paths
and consumers. Follow producer → payload → boundary → consumer → persisted effect;
check every producer and both success and failure. Detect success-shaped no-ops,
missing invalidation, and options never threaded by callers. For a cache or state
transition, exercise consecutive calls when persistence is the claim.

Count the affected population of a defect before calling it fixed. Inspect
neighboring surfaces and analogous operations, not just the reported file. Check
that adjacent fixes compose and that a plan, test or migration has not recreated
the same unsupported assertion. Before removing a producer, identify what only
it feeds, including inherited layout and interaction contracts.

A reversal or deletion is a write. Preserve uncommitted work before comparisons;
restoring HEAD is not restoring the prior working state. Diff or hash the reversal.
Open and verify the destination before removing an original. Respect generated
files, frozen data, worktree isolation and shared-resource rules from the project.

## Keep coordination proportional

Use specialized reviews or agents when requested or when a concrete project risk
trigger calls for them. When delegating: pin and verify the working directory and
branch; confirm tool/write capabilities; give the minimum necessary context; and
check returned artifacts and claims yourself. A conformance report is not a
surface test: drive the actual user path where that is the acceptance criterion.

Record durable lessons in the procedure, source, configuration or check that
controls the behavior, in the project’s designated home. Memory is not enforcement.
Do not turn one incident into a universal rule. Work parked for later needs an
owner, an actionable next step and a condition for completion; otherwise resolve
or explicitly discard it instead of creating an unowned list.

For diagnostic rationale and examples, read only the relevant section of
[diagnostic examples](references/diagnostic-examples.md). The rules needed for
ordinary work are all above; the examples are optional.
