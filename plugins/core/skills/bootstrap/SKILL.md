---
name: bootstrap
description: "Use when setting up or deliberately updating a project’s AI development instructions and project-specific configuration for the shared dotclaude plugins."
---

# Project bootstrap

Keep the reusable methodology in the installed plugin. Author only project-owned
identity, architecture, routing and verification facts. Existing instructions,
user intent and host permissions take precedence over this setup procedure.

## Inventory before choosing a mode

1. Verify what plugins/skills are actually available. Hook installation, trust and
   execution are separate observations; an enabled plugin is not proof a guard ran.
2. Read governing instructions and inspect the top-level structure, manifests,
   existing config and documentation indexes. Inventory the size and homes of
   `.claude/` and `docs/`; do not read both trees in full before choosing scope.
3. Select **fresh setup** when no infrastructure exists, **targeted update** for
   missing or stale project facts, or **already covered** when the request needs
   no new setup. A large existing canon is preserved and updated by relevant
   section, not replaced based on line count. An explicit replacement request
   requires its concrete scope and consequences to be understood first.
4. Read the source and additional documents needed for that mode: architecture
   boundaries, actual build/test/lint commands and relevant surfaces/integrations.
   Summarize the observed project shape and what remains unknown.

## Resolve only missing intent

Use the relevant section of [interview.md](interview.md) for unresolved identity,
audience, architecture decisions or non-visual quality goals. Prior answers and
existing project standards are sufficient. Ask a focused question when the user
alone can settle it; do not enforce a fixed interview or number of routing rows.
A project without a product moat or a visual surface need not invent either.

## Prepare the project layer

- **Local canon:** concise identity and architecture, boundaries with rationale
  and actual enforcement, relevant task routing, and real verification commands.
  Preserve the project’s shared understanding; do not reduce its canon to a router
  if that would hide facts every session/runtime needs.
- **Method pointer:** when requested by the project’s setup, point once to the
  shared operating-discipline skill. Do not paste the whole methodology.
- **Config:** merge only the project-tunable blocks in `dotclaude.yml` that the
  user opted into. Keep keys compatible with the shared config reader and leave
  unrelated settings untouched.
- **Knowledge homes:** document actual navigation and authority roles. Create only
  directories/artifacts needed by the task. Historical docs are evidence with a
  status; do not change archive access permissions as a setup side effect.
- **Specialized setup:** coding/testing/design/worktree own their project-specific
  artifacts. Invoke only the requested or needed domain, and reuse existing output.
  Shared audit roles, process skills and universal hooks are not project copies.
- **Project-only hooks:** use a shipped configurable template only when the desired
  boundary cannot be expressed through existing shared configuration, the user has
  authorized installation, and the fixture check demonstrates the actual verdict.

## Review, apply and verify

Prepare a concrete diff or draft for the affected files. Resolve unclear new
intent before applying it; honor authorization already given for this scope.
Do not reject a clear “ok” merely because it is not a prescribed phrase. Stage
large replacements for review; narrow authorized edits can be applied directly.
Merge current project content by section, never overwrite unrelated work.

Verify paths, config resolution and the actual commands or hook behavior affected
by the setup. A direct policy-script test does not establish host hook trust or
registration; state that distinction and the platform-specific verification needed.
Follow project commit/delivery rules. Report project artifacts written, shared
capabilities consumed and concrete remaining unknowns. A setup is not evidence
that every available audit or test suite has run.
