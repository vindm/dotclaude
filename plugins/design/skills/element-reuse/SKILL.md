---
name: element-reuse
description: "Use when reusing a user-visible string or component in a new context, or when auditing suspected context-mismatched reuse."
---

# Element reuse

Check whether an element’s meaning remains true in its new context. Its origin
on a different screen is a reason to inspect it, not a reason to reject it.

1. Locate the existing and proposed usage in source. Read enough surrounding code
   to identify its promise, referent, effect, prerequisites and when users see it.
   Use supplied fixture facts for hypothetical decisions; do not invent file:line
   evidence or claim a repository was inspected when it was not.
2. Compare audience knowledge, frequency, action semantics, access/confirmation
   rules, state and localization context. Inspect relevant entry paths when these
   facts depend on them; use journey-mapping only for an unresolved journey question.
3. Decide **compatible**, **mismatch**, or **unverified**, explaining the concrete
   reason. Preserve reusable neutral primitives and shared behavior. A mismatch
   needs a context-appropriate variant or changed usage; it does not automatically
   require a new component or duplicated implementation.
4. For implementation/audit, verify the actual rendered use and handler against
   the intended context. Reuse current evidence when the relevant implementation
   has not changed. Report findings with location, user impact and a targeted fix;
   severity follows harm and reach rather than the fact that copy was reused.

Examples: a Save action can serve settings and a daily editor when it saves the
same kind of draft with the same semantics. An onboarding introduction repeated
on a returning user’s daily dashboard misstates their familiarity. A generic
error label reused for success misstates the outcome. Check the project’s voice
and terminology rather than imposing a universal register by surface category.

A compact comparison table helps when several reuses are in scope. For one element,
a short evidence-backed decision is enough. A full audit covers all in-scope
reuses and states its coverage; a local check does not become a whole-product audit.
