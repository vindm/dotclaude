# Bounded polish with evidence

Teaching material for project setup. The canonical runtime procedure is
[iterative-polish-autoloop](../skills/iterative-polish-autoloop/SKILL.md); consume
it directly. Do not generate a duplicate project skill or review agent.

A useful loop improves an observed problem and checks its consequences. It
fails when it polishes a stale capture, hides partial output behind completion
chrome, changes its test fixture to manufacture success, or continues after the
user stops it. More iterations and repeated unchanged checks are not evidence.

Derive the fixture/reset mechanism, capture target, real entry paths, design
contract, validation commands, artifact location, and safety invariants from the
project. Derive read-only backend probes from the actual data claims and their
authoritative producers; a visual-only change does not need database ceremony.
Record limitations when a required capture or claim cannot be verified.

Set a bounded objective and iteration/time limits. Capture a full baseline of
the declared scope, then group compatible fixes when they share one verification
boundary. Check changed surfaces and affected dependencies; broaden verification
when a change crosses that boundary. Finish with a full regression of the declared
scope. Keep enough evidence to attribute changes without demanding a new complete
flow capture for every isolated correction. Honor a user stop immediately; do not
complete another iteration first. Replan a plateau within the remaining budget.

For counts, name the population and completion claim. “Selected: 2/2 complete”
and “All items: 2/8 complete” can both be truthful. Overall “All done” after only
2 of 8 items is misleading. Probe persisted results when needed to settle that
claim; do not assume one denominator or pipeline status tells the whole story.
Project-specific safety invariants and authorized scopes remain binding: reset,
mutation, migration, and delivery actions gain no permission from the loop.
