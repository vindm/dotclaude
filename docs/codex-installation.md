# Codex installation and verification

The Claude Code and Codex packages consume the same skills, review roles,
principles and policy scripts. Build the Codex packages with:

```bash
python3 scripts/build_codex.py /tmp/dotclaude-codex-build
```

The destination contains `dotclaude` and `dotclaude-design`. Register them in a
Codex marketplace and install with the native plugin installer. Rebuild into a
fresh directory when updating; never patch an installed cache. The version comes
from the shared Claude manifest. This adapter currently requires Python 3.9+,
Bash, jq and git on PATH; macOS is tested. Native Windows execution is unverified.

## Discovery

The runtime mapping is supplied as CODEX.md in each built package. Project AGENTS.md
should point to its governing canon; source skills remain shared with Claude Code.
Generated review skill entries expose methodology, not native model-specific roles.

## Hook transport

The builder translates the existing 11 command-hook registrations automatically;
there is no second handwritten policy list. The bridge translates Codex's patch
payload into file events, including all files, deletions, and both move paths.
Paths are normalized including symlinks. Unsupported payloads fail closed.

Memory writes inspect proposed content, not the old note's permission metadata.
Ambiguous memory patch context is refused conservatively. The native file-backed
memory root defaults to `$CODEX_HOME/memories` (or `~/.codex/memories`); set
`DOTCLAUDE_MEMORY_DIR` to override it. This does not control opaque app memory or
memory services accessed through MCP. The inherited shell memory detector examines
top-level Markdown notes and uses modification times; it is not a universal write
interceptor. The shell checkout detector reports newly dirty paths, not every
rewrite of already-dirty files. These inherited limits apply on both platforms.

Project configuration is found by walking ancestors, then the main checkout's
ancestors for an external linked worktree. SessionStart reads the configured
repository even when the project root is not itself a repository. It seeds shell
baselines before the first command. Session state IDs are hashed and namespaced
for Codex. Feedback is returned in native structured context; PostToolUse reports
cannot undo a completed write. Credential reports print line numbers, not keys.

## Activate and verify

Install both plugins, start a new session, and review their command hooks using
Codex `/hooks`. Installing a plugin does not grant hook trust. Review the exact
commands and grant trust in the native UI; do not fabricate trusted hashes or use
a bypass flag as installation verification. Changes can require another review.

Verify discovery of `dotclaude:operating-discipline`, `dotclaude:code-review` and
`dotclaude-design:design`. In an isolated project, configure worktree isolation and
try a forbidden edit to main: it must be refused before the file changes. A valid
worktree edit must pass. A direct bridge test proves transport and policy behavior;
it does not prove that the host dispatched or trusted the hook.

The old Claude prompt-type PermissionRequest hook has no automatic translation.
Keep its policy in project instructions until a deliberate command-hook equivalent
exists. Do not install stale instrumentation pointing at missing scripts. Global
terminal-status hooks are separate integrations and are not part of dotclaude.

Cowork uses a separate plugin execution environment. Claude Code installation
alone does not establish that a Cowork session loaded the plugin. Check actual
session discovery and hook execution before reporting Cowork protection as active.

Reference: [Codex hooks](https://learn.chatgpt.com/docs/hooks).
