# Design intent questions

Use only the section needed to fill a real gap in the two-artifact contract in
[SKILL.md](SKILL.md). Keep questions conversational and small; prior answers and
project evidence count. No fixed number of questions, apps or configuration knobs.

## Audience and scope

Who uses the surface, to do what, and how often? Which platform or surface is the
current priority when several exist? What is the accepted quality/accessibility
bar? Internal users still have usability, voice and accessibility needs; internal
status alone does not remove them. Platform libraries and capture commands are
usually discoverable from source and should not be re-asked.

## Benchmarks and acceptance

Which existing product or project standard demonstrates the quality wanted here,
and in what dimension (density, navigation, feedback, motion, keyboard use)? What
should this product avoid? Ask for a concrete example when adjectives leave the
choice ambiguous; do not demand a quota of reference apps. If no reference is
available, propose observable criteria, label the assumption, and resolve the
choice without fabricating the user’s taste. What would make the user comfortable
demonstrating this surface, and what would stop them shipping it?

## Voice and prior knowledge

Is the copy functional-only or does it have an authored voice? Ask for one existing
phrase that works and, if useful, one that does not. What should the user already
know here, and what information have they supplied? Which phrases are actually
forbidden by the project? An assistant introduction may suit onboarding and fail
on a recurring surface; neutral actions may fit both. Read the actual project
voice rather than imposing a universal no-apology or no-tutorial rule.

## Design-system decisions

Inspect the token/theme source and representative components first. Ask only about
unresolved ownership, preferred primitives, semantic state roles, regeneration or
platform exceptions. Record relevant motion/reduced-motion, contrast, text scaling,
localization and device constraints in the reference. Do not invent absent presets.

## Failure experience

Ask about recurring user-visible failures not already captured. Read relevant
commits/diffs when they can confirm the shape and current applicability. Cite the
actual path/commit when available; distinguish a user report from verified code
history. A young project may have no historical examples. The artifact should
record useful failure classes, not a required number of stories.

## Resolve and apply

Summarize the meaningful new decisions with their source (user, existing standard,
observed code, or assumption). Resolve ambiguous intent before applying it. Honor
clear authorization already given; when it is still needed, ask about a concrete
draft/diff rather than about an unprepared plan. Follow the apply/verify contract
in SKILL.md; this question bank adds no separate approval or commit gate.
