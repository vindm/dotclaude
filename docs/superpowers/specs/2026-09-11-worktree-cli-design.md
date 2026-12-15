# Shared worktree executor

Approved intent: move deterministic worktree mechanics from generated lifecycle
skills into one tested executor, retaining project policy as data and judgment in
a short setup/usage skill. Python 3.9+ standard library and Git only; shared source
for Claude and Codex. Existing guard enforcement and host permissions remain.

## Contract

Entry: `python3 <plugin>/skills/worktree/scripts/worktree.py --config <dotclaude.yml>`.
Explicit config path prevents nearest-directory ambiguity. Existing `policedRepo`
and `namePrefix` keys retain their meaning. New `worktree.recipe` points to a JSON
file relative to the configuration directory. Legacy `setup` remains display-only.
No inferred execution of old hint strings. Recipe version 1 contains `setup` and
`verify` arrays of nonempty argv arrays, and optional `requiredPaths`. Commands run
without a shell, in the verified absolute worktree directory. Environment exposes
`DOTCLAUDE_WORKTREE`, `DOTCLAUDE_MAIN`, and `DOTCLAUDE_PROJECT`. Shell recipes require
an explicit shell argv. Recipe code has the caller's permissions, not a sandbox.

- `create <slug> [--base <ref>]`: validate recipe and Git topology before mutation;
  create a new `feat/<slug>` branch beside the configured main checkout, confirm
  registration/branch/common repository using Git, run setup, check required paths,
  run verify. Return absolute path, branch, HEAD, configuration, and status in JSON.
  Failure preserves the created tree and reports its path; never force rollback.
- `status <absolute-path>`: identify a registered linked worktree in this repo;
  report tracked, untracked and ignored changes plus locks and Git operations.
- `verify <absolute-path>`: run required checks only, never implicitly repeat setup.
  An empty verify list reports `not_configured`, never `passed`.
- `remove <absolute-path> --merged-into <ref>`: refuse main, foreign, locked, dirty,
  ignored/untracked data, in-progress operations, and unmerged commits. Require a
  distinct integration ref containing the worktree HEAD. Use Git without force;
  retain branches. Commit, merge, push, branch deletion and shared-resource leases
  remain explicit project operations outside this executor.

All handled failures produce JSON with `ok: false`, a stable error code, and any
known worktree path. Child command output goes to stderr so stdout stays JSON.
Git invocation uses argv, no interpolated shell. Slugs/prefixes cannot escape the
sibling path; invalid or occupied paths/branches fail without modifying them.

## Verification

Real temporary repositories exercise nested roots and spaces, unrelated cwd,
recipe preparation, failure preservation, duplicate creation, invalid/legacy
configuration, required paths, missing verify, dirty/ignored work, foreign/main
paths, locked trees and unmerged commits. A clean integrated tree can be removed.
Run existing hook/adapter tests and validate generated packages. Read installed
files to verify delivery. Do not infer native hook trust from bridge tests.
