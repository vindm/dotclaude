# Worktree discipline

Concurrent sessions in one checkout share both files and a Git index. Dedicated
worktrees separate these resources. The shared main-checkout guard enforces the
project's configured boundary; the shared executor performs repeatable lifecycle
operations. The [worktree skill](../skills/worktree/SKILL.md) owns setup and usage.

## Responsibilities

- **Judgment:** choose the repository, exemptions, preparation needs, acceptance
  checks, integration policy and shared-resource coordination.
- **Project data:** keep guard configuration in `dotclaude.yml` and executable
  argv preparation/checks in the referenced JSON recipe.
- **Execution:** use the shared tool to create, identify, prepare, verify, inspect
  and safely remove a worktree. Do not regenerate its implementation per project.
- **Enforcement:** consume the shared hook. It is registered by the plugin and
  inert without a project `worktree:` block. Creation tooling does not replace it.

## Decisions that must survive automation

**Executable Markdown is code.** Runtime policies, prompts and agent instructions
are behavior, regardless of extension. Resolve exemptions from the project's
approved policy; do not infer a blanket `*.md` exemption. Reuse existing decisions.

**A fresh checkout lacks local environment files.** Identify what the actual build
needs: an approved template, a shared dependency symlink, regeneration, or nothing.
Keep commands in one project-owned recipe or existing script. Never automatically
execute legacy hint strings or copy credentials discovered in the main checkout.

**Only execution proves preparation.** Run a real disposable worktree through its
recipe and required checks. Missing checks are unverified, not successful. Inspect
all generated dirt; a build touching a file does not authorize deleting it. Shared
resources outside Git still need their existing coordination and permissions.

**Identity comes from Git.** The executor confirms registration, common repository,
absolute root and branch. Use its returned absolute path in later calls; a relative
path reconstructed from another cwd can land in a stray directory. A failed recipe
preserves the worktree and reports its location instead of destroying evidence.

**Removal is a write.** Require clean tracked, untracked and ignored state, no lock
or unfinished Git operation, and integration evidence. No forced removal, reset or
implicit branch deletion. Pause concurrent writers before removal; checks alone
are not a lease. The tool's local ancestry result does not prove remote delivery.

**Activation needs host evidence.** A direct script test proves configuration and
policy behavior; it does not establish native dispatch or trust. Plugin updates can
leave an active turn referencing an old cache path. Recheck actual host state when
it refreshes and report what was observed; do not assume all hosts require the same
restart procedure. Never patch cache or bypass hooks to manufacture verification.

## What remains project-specific

Integration can involve review, commit, merge/rebase, release gates and authorized
remote delivery. Those decisions retain their canonical project home. The executor
handles create/status/verify/remove and leaves commit, merge, push and branch
cleanup to explicit project operations. A local instruction can point to the shared
skill and exact config/recipe paths; it need not duplicate Git mechanics.

Worktrees do not isolate shared data, device pools or ports. Retain a narrow lease
when the project needs one. Acquire it atomically, inspect unfinished operations,
and resolve ownership rather than treating an arbitrary age as permission to break
another session's lock. Work inside separate worktrees needs no global edit lock.
