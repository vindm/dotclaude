# Shared Worktree Executor Implementation Plan

**Goal:** Replace repeated prose execution with one shared, tested worktree CLI.
**Architecture:** Project YAML selects a strict JSON recipe; a Python entry point
executes Git lifecycle operations and argv recipes. The existing hooks retain
policy enforcement. Setup/usage skill provides decisions, configuration and errors.
**Tech Stack:** Python 3.9+ standard library, Git; no new runtime dependencies.
**Spec:** ../specs/2026-09-11-worktree-cli-design.md

## Tasks

- [x] Add executable fixture tests in `plugins/core/skills/worktree/scripts/test_worktree.py`.
  Test `create`, `status`, `verify`, `remove` through subprocesses against actual
  temporary Git repos. Observe missing-executor failure before implementation.
- [x] Implement `worktree.py` (CLI/lifecycle) and `_project.py` (config/recipe/Git
  helpers), using the existing config reader. Run
  `python3 plugins/core/skills/worktree/scripts/test_worktree.py` until all pass.
- [x] Replace generated lifecycle instructions in `skills/worktree/SKILL.md` and
  `principles/worktree-discipline.md`; document recipe schema and migration in
  `skills/worktree/references/recipe.md`. Update interview and hook hints without
  altering guard verdicts. Exercise a configured project through the built package.
- [x] Independently review implementation and run existing adapter/hook checks.
  Record scope and actual results in `docs/worktree-cli-smoke-test-2026-09-11.md`.
- [x] Bump core manifests/marketplace/changelog together; build, validate, commit,
  prepare the native source package. Install between agent turns, then compare
  installed hashes; active-turn self-update is deferred because it invalidates
  the running hook path.

## Global constraints

Honor prior authorization. No generated per-project executor or lifecycle skill.
Preserve old hint-only setup semantics. No force, reset, implicit merge/push, or
secret-file discovery/copy. Keep stdout machine-readable and failures recoverable.

Installation verification remains pending until the between-turn update.
