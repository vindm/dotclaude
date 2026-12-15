---
name: worktree
description: "Set up project worktree policy or create, inspect, verify and safely remove worktrees through the shared executor. Use when work requires an isolated checkout or when configuring concurrent development."
---

# Worktree policy and execution

Use the shared [executor](scripts/worktree.py) for repeatable mechanics. Project
configuration supplies policy and preparation commands. Do not generate a local
executor or a second lifecycle skill. Existing project instructions and host
permissions govern invocation, shared resources, integration, and delivery.

## Use an already configured project

Resolve the project's canonical `dotclaude.yml` from its instructions. Pass that
explicit file; do not substitute a nearer configuration in another checkout.
Resolve `<executor>` from this installed skill's `scripts/worktree.py`:

```text
python3 <executor> --config <absolute-dotclaude.yml> create <slug>
python3 <executor> --config <absolute-dotclaude.yml> status <absolute-worktree>
python3 <executor> --config <absolute-dotclaude.yml> verify <absolute-worktree>
python3 <executor> --config <absolute-dotclaude.yml> remove <absolute-worktree> --merged-into <integration-branch>
```

`create` creates a new `feat/<slug>` branch beside the configured main checkout,
prepares it, checks required paths and runs verification. Its optional `--base`
is resolved in that main checkout; the default is its committed HEAD. Use the
returned absolute `path` for every later tool call. Creation does not carry over
uncommitted main-checkout edits. Inspect existing work when that distinction matters.

Read the JSON result and exit status. Child command output goes to stderr.
`verification: not_configured` is not a passing build. A failed setup/verification
preserves its worktree and reports the path: inspect it with `status`, resolve the
cause, and run `verify`. Verification does not rerun setup. Recovery of a partially
executed setup is project-specific; do not blindly replay side effects or delete
its evidence. Do not infer executable commands from legacy `setup` hint strings.

Before `remove`, complete the project's applicable gates, authorized commit,
integration and delivery, and use the actual integration branch as `--merged-into`.
The command checks ancestry and refuses main, foreign/unregistered/locked trees,
unfinished Git operations, or any tracked, untracked or ignored changes. It never
forces removal or deletes the branch. A refusal requires inspecting the actual
work; it is not permission to discard it. Branch deletion, merges, pushes and
leases remain explicit project operations. An ancestry check is not remote
publication proof. Stop other writers before removal; this tool is not a lease.

## Configure or migrate a project

1. **Establish scope and decisions.** Inspect repository topology, current worktree
   policy, build commands and environment requirements. Reuse approved choices.
   Ask only for material unresolved decisions: which main repository, exemptions,
   preparation recipe, verification gates, and shared resources. Executable
   Markdown is behavioral source; do not automatically exempt it as documentation.
   [Interview topics](interview.md) are optional. Read the
   [discipline rationale](../../principles/worktree-discipline.md) only when those
   decisions need explanation.
2. **Write data for the shared mechanisms.** Read the [recipe contract](references/recipe.md)
   and add `worktree.recipe` to the existing two-level `worktree:` configuration.
   Write a versioned JSON recipe using the project's actual commands and paths.
   Preserve `policedRepo`, `namePrefix`, `exempt`, and unrelated configuration.
   Keep existing authoritative preparation scripts; call them instead of copying
   their logic. Preparation may need a template, shared dependency symlink,
   regeneration, or nothing. Do not discover/copy credentials by default.
3. **Migrate explicit behavior.** Existing `setup` lines remain hook hints, never
   automatically executable code. Convert only reviewed, authorized operations to
   argv arrays. Move deterministic lifecycle prose into recipe data and shared
   commands; retain project-specific decisions and integration/lease rules in
   their canonical instruction home. Replace redundant local skill bodies with a
   short project pointer only within the authorized migration scope.
4. **Prove the result.** Create a real disposable worktree through the executor;
   inspect its output and fresh verification results. Test the existing guard's
   block, exempt and valid-worktree cases against this project's configuration.
   A direct hook invocation tests policy, not native host dispatch/trust. Inspect
   every dirty path after setup/build. Preserve unexpected files; only remove
   reviewed disposable artifacts before ordinary non-force worktree removal.
   An empty verification recipe leaves build health unverified.
5. **Record the usable entry point.** A short canonical instruction names the
   shared skill, exact config/recipe paths, project gates and any surviving lease.
   No local hook copy or duplicate lifecycle procedure is needed. Report actual
   verification and any unresolved host activation. Updating an active plugin can
   leave a turn using a stale cache path; recheck after the host refreshes before
   declaring a restart mandatory or repeatedly retrying the same missing hook.

The shared guard is registered by the plugin and inert without project opt-in.
Configuring this executor does not grant permissions, install dependencies,
change hook trust, select models, or authorize remote delivery. When a config or
recipe is missing, complete the setup above instead of inventing defaults for
project policy. For errors and schema details, consult the recipe reference as needed.
