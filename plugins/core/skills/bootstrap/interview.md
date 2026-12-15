# Bootstrap intent questions

Use a section only for information still missing after the scoped scan in
[SKILL.md](SKILL.md). Existing project decisions and prior answers count. Questions
serve the concrete artifact; they are not a fixed multi-phase interview.

## Identity

What does the project do, for whom, and what boundary or constraint makes it
different? Ask about audience, deployment or team context only when it changes
routing or safety. Do not infer maturity from age/file counts or require a customer
quota, commercial moat or secondary product story. Record uncertainty plainly.

## Architecture

Inspect manifests, imports and current instructions before asking for the intended
layer boundaries or exceptions. Which constraints are requirements, and where are
they enforced? Do not turn every preference into a hook or prescribe a language-wide
file ceiling. The coding/worktree setup skills own those choices when requested.

## Quality

What observable outcome would make this useful to its actual audience? For an
API/CLI/library, ask about important ergonomics and failure behavior; use a named
comparison with its dimension when it helps. Design/voice benchmarks belong to the
design setup. Internal use does not automatically lower the project’s quality bar.
Preserve already-stated verification and acceptance requirements.

## Knowledge homes

Use current documentation indexes and authority roles. Ask where a new artifact
belongs only when no convention settles it. Create useful documents with real
content, not a fixed directory taxonomy or empty capability-map scaffold. Distinguish
executable source, approved requirements, current descriptions and historical
records. Preserve memory/archive locations and access policy unless a change was
explicitly requested and authorized.

## Before applying

Summarize new decisions and their sources, show the concrete draft/diff, and settle
remaining ambiguity. Clear authorization already given is sufficient; silence is
not authorization and a clear “ok” can be. This question bank adds no per-phase
approval gate. Apply and verify through SKILL.md; preserve shared plugin roles,
skills and hooks rather than generating project copies.
