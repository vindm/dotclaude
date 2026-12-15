---
name: persona-testing
description: "Use when writing or reviewing user-visible copy whose audience knowledge, usage frequency or project voice could change its meaning or suitability."
---

# Copy through the reader’s eyes

Use the project’s audience, voice and terminology; do not impose the plugin’s
preferred personality. Choose lenses relevant to the actual readers and surface:

- **Knowledge:** what has this reader already learned or supplied? An introduction
  may suit onboarding; it misstates familiarity when repeated on a daily dashboard.
- **Situation and frequency:** will the copy work under the expected repetition,
  urgency and cognitive load? A one-time explanation need not read like daily status.
- **Voice and promise:** does the wording match the project’s stated register and
  the action or state actually delivered? Apology, tutorial or enthusiasm are not
  universally wrong; assess them against this project and moment.

Adapt lenses for a CLI, documentation, administrative tool or consumer experience.
For mixed audiences, state the branch or uncertainty instead of forcing one fixed
persona. A test that does not apply is not a failure or a reason to rewrite copy.

For a local change inspect changed strings and the context affected by that change.
For a full copy audit enumerate all in-scope elements and state coverage. Verify
actual strings in source/rendered output; supplied fixture text supports hypothetical
decisions only. Apply the project’s real deny-list as a separate mechanical check.

Report concrete mismatches with location, user impact and proposed wording or usage.
Compatible copy needs no rewrite. For several elements, a table can show relevant
lens, evidence and verdict; a single string can use a short explanation. Severity
follows impact, not whether one lens disliked a phrase. Verify final implemented
wording when it changed or relevant evidence is stale; do not rerun an unchanged
whole-product matrix for every edit.
