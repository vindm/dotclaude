# Worktree executor verification — 2026-09-11

Core 3.7.0 adds a shared Python 3.9+ / Git executor. Design remains 3.2.0.
The generated worktree entry decreases from 11,785 to 5,915 UTF-8 bytes. Runtime
logic now lives in executable files; this byte reduction is not a latency or
billing measurement. Existing hint-only configurations are not silently migrated.

## Executed regression tests

`python3 plugins/core/skills/worktree/scripts/test_worktree.py`: 25 passing tests
against real temporary Git repositories on the system Python 3.9 runtime. The
same suite also runs from the built native package. Cases include nested roots,
spaces, unrelated cwd, setup argv/environment, failure preservation, required
paths, missing verification, no setup replay, duplicates, invalid recipe/slug/
repository, ignored/untracked changes, locks, unfinished operations, integration
ancestry, and branch changes caused by verification.

Tests were introduced before their corresponding fixes. The initial executor
contract failed because no executor existed. Later reproductions exposed a false
success after verification switched branches, changes hidden by index flags,
inherited Git routing variables redirecting recipe commands, and malformed path
input escaping JSON diagnostics. The regression tests failed on those behaviors
before correction. No mock Git and no prose-content unit tests were used.

Independent implementation review reproduced two high-impact defects and one
input-contract defect:

- `assume-unchanged` and `skip-worktree` could hide unsaved file content from status.
  Removal now rejects these flags and status reports their affected paths.
- Recipe subprocesses inherited Git routing/index variables, which could direct
  operations at main. Internal and recipe commands now share sanitized routing
  environment; a real staging test verifies the target index changes and main does
  not. Explicit recipe code remains subject to caller permissions, not a sandbox.
- Invalid path strings containing NUL now return structured errors.

A focused independent re-review passed all four associated regression tests and
additional targeted probes; no remaining actionable findings were reported in
that scope. This is not proof of correctness for every Git extension/configuration.

## Forward consumer smoke

A separate actor read the new skill and recipe reference, then configured a
synthetic project with a repository below its root and spaces in directory names.
The supplied decisions specified its prefix, exemption, existing verification
command, no setup needs, and no remote operations. No questions were needed.

Authored outputs: a short canonical instruction, `dotclaude.yml`, and a version-1
JSON recipe calling the existing project check. No copied executor, generated
lifecycle skill, project hook, or new dependency was created.

Observed sequence:

1. `create` returned the registered absolute path, feature branch, clean changes
   and `verification: passed`.
2. `status` and `verify` used that returned path and exited zero.
3. Direct guard invocation blocked a substantive main-checkout edit (exit 2),
   allowed the explicit exemption (exit 0), and allowed a worktree edit (exit 0).
4. Non-force `remove --merged-into main` succeeded because the fixture remained at
   its already-integrated base commit. The directory and registration disappeared,
   main stayed clean, and the feature branch was retained.

The output JSON, project recipe and direct guard results were inspected by the
primary reviewer. Guard evidence here is direct script execution, not a native
host dispatch or trust test.

## Packaging and compatibility

- Both generated native plugins validate; all 24 skill entries validate.
- All 17 existing Codex hook-bridge tests pass.
- All 9 existing main-checkout shell-write guard cases pass.
- Hook enforcement predicates are unchanged; its blocked-edit hint now routes
  configured recipes to the shared CLI and retains legacy setup hints otherwise.
- Changed Markdown links resolve and `git diff --check` passes.
- Core manifests and marketplace agree on 3.7.0; design remains 3.2.0.

## Operational limits

Commit, integration strategy, remote delivery, branch deletion and shared-resource
leases remain explicit project operations. Removal does not fetch, push, clean
ignored artifacts or break locks. Stop other writers first: the ignored-file
check is not an atomic lease. A missing verification command is `not_configured`.
Preparation failures preserve evidence and require informed recovery.

During the preceding core update, installation removed the old cache directory
while the active turn still referenced its hook. A later user turn refreshed the
plugin and commands worked again; a full application restart was not demonstrated
necessary. Prepare and validate a new native source package first, then install
from a separate terminal between agent turns with `codex plugin add dotclaude@personal`.
Verify the installed version and file hashes on the next turn. Do not patch old
cache paths, disable enforcement, or claim installation from build validation.
