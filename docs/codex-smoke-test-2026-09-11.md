# Codex adapter verification — 2026-09-11

Test population: 17 bridge scenarios on real temporary repositories, with linked
worktrees and synthetic native-memory directories; all pass in source and built
packages. No real project files, messages or credentials are used as fixtures.

- Main edit denied; linked worktree allowed; nested cwd and configured exemption.
- Second file in a patch, both sides of a move, deletion, symlink normalization.
- External worktree resolves the configuration through the common git directory.
- Malformed patch fails closed; memory declarations are checked on proposed content.
- Removing an allowed note type is denied; ambiguous memory context is denied.
- Post-edit secret feedback is redacted and checks disk, not claimed patch content.
- File ceiling, SessionStart git context, first shell write and native-memory write.
- Destructive git command denied, ordinary status allowed; Stop claim/no-claim pair.
- SessionEnd advisory reports WIP without blocking.

Negative control: in a separate built copy, disabling the shared-script dispatch
makes `test_main_block_and_worktree_allow` fail (`0 != 2`). The original source and
package were not mutated. This proves the fixture would detect missing enforcement.

All five existing Claude shell-hook suites pass: memory pre/post, delivery claims,
git safety and main-checkout shell detection. Both native package manifests and
their skill metadata pass the Codex plugin validator.

These results prove transport and policy behavior when invoked. Native host
discovery, explicit hook trust and actual dispatch in a new app session are a
separate acceptance step. Until that step passes, do not describe host protection
as active. See [activation procedure and inherited limits](codex-installation.md).
