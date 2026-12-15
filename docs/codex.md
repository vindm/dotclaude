# Codex runtime mapping

Read once per session when using dotclaude. Use the host’s actual capabilities and
permissions; Claude tool names or agent frontmatter do not configure Codex models.
User instructions and host constraints retain their normal precedence.

- Read/search with available file tools, edit through the host’s patch/file tools,
  and run commands through its shell tool. A slash-command denotes a skill entry,
  not a shell command. A link is not a loaded instruction: read required material
  explicitly in bounded portions and recover any truncation before dependent work.
- The plugin root is two parents above a skill directory. Resolve plugin-relative
  references there; do not assume a shell has `CLAUDE_PLUGIN_ROOT` set.
- Resolve project artifacts through `dotclaude.yml`, relative to its directory.
  Respect the project’s designated configuration rather than a nearer stale copy.
  Review inline when delegation is unavailable or unnecessary, and disclose that
  it was not independent. Pin workspace and branch when delegating.
- Hook installation, trust, host dispatch and a direct script test are separate
  facts. Do not claim a guard is active without observing the relevant host path.
  Preserve trust decisions; never fabricate trust hashes or use a bypass to verify
  installation. Claude’s prompt PermissionRequest hook has no automatic translation.
- The native bridge covers parsed patch events, including moves/deletions; its
  inherited shell detectors have narrower visibility. The checkout shell detector
  sees newly dirty paths, not every rewrite. The memory shell detector uses mtimes
  and top-level Markdown notes. PostToolUse reports cannot undo a completed write.
  Native file-backed memory defaults to `~/.codex/memories` (or the configured
  override); this does not govern opaque app memory or MCP memory services.
- Cowork is a separate execution environment; a Claude Code or Codex installation
  does not establish that a Cowork session loaded or trusted a hook.

For installation, packaging, hook debugging or host activation, read
[codex-installation.md](codex-installation.md). Those procedures are not prerequisites
to an ordinary code or design task. Rebuild/reinstall changed plugin sources with a
new version; never patch the installed cache as the durable fix.
