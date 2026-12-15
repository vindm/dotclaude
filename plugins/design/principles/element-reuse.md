# Reuse that preserves meaning

Teaching material for project setup. The canonical runtime procedure is
[element-reuse](../skills/element-reuse/SKILL.md); consume it directly instead of
authoring a parallel project skill or review agent.

Reuse saves maintenance when an element makes the same promise in both places.
It fails when a familiar label or component conceals a different referent,
effect, prerequisite, or assumption about the user's knowledge. Screen labels
such as settings and daily dashboard are useful context, not universal verdicts.

Derive the project's component and copy locations from its actual sources.
Trace handlers and relevant confirmation/access rules, then compare the promise,
referent, effect, user knowledge, and exposure frequency of existing and proposed
uses. Consult the project's configured design and voice contracts where relevant;
keep these project facts separate from the shared procedure.

For example, a neutral “Save” can reuse its button and key between settings and
a daily invoice editor when both save the same draft under the same rules.
Different destinations alone do not justify duplicate keys. Conversely, “Hi,
I am your assistant. Let me show you around” repeatedly shown after onboarding
implies a first meeting that no longer exists. That reuse needs changed copy or
an appropriate first-use condition, even if its import and layout are correct.

Support findings with actual usages and surrounding code, or clearly identified
supplied artifacts. A search miss is not proof of absence beyond its search scope.
State unresolved behavior as unknown, not as an established mismatch. Reject
reuse for a demonstrated misleading promise or unmet contract; justify caution
with the specific unresolved issue. Severity follows the user consequence and
project rubric, not the mere presence of reuse. Preserve project-specific safety
invariants and the user's authorized scope.
