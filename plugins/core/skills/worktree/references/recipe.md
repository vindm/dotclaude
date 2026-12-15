# Worktree executor contract

The same Python 3.9+ / Git implementation ships in both host packages. Invoke
`../scripts/worktree.py` relative to this reference. No package installation is
needed beyond the plugin's existing runtime requirements.

## Project configuration

Keep `dotclaude.yml` two levels deep, so the existing optional-YAML reader works:

```yaml
worktree:
  policedRepo: engine
  namePrefix: engine-wt-
  exempt:
    - "README.md"
  recipe: .claude/worktree.json
```

`policedRepo` identifies the **main checkout root**, relative to this config file.
It may be `.` when the project root is the Git root. `namePrefix` defaults to
`wt-` and contains only letters, digits, underscores, dots and hyphens, starting
with a letter or digit. The executor creates sibling directories of that repo.
The configuration path is always explicit; it is not discovered from shell cwd.
`recipe` resolves relative to the config directory. Existing `setup` and
`skillPath` keys remain compatible with legacy hook hints.

## Recipe version 1

```json
{
  "version": 1,
  "setup": [["python3", "tools/prepare_worktree.py"]],
  "verify": [["python3", "tools/check.py"]],
  "requiredPaths": ["README.md"]
}
```

The example command names are illustrative: use only actual reviewed project
commands. `setup`, `verify` and `requiredPaths` default to empty lists; unknown
keys, invalid argv arrays and unsupported versions fail before creation. Required
paths must exist within the worktree, without traversal or absolute paths.

Commands are argv arrays, run in order with the worktree as cwd. There is no
implicit shell, token substitution, environment expansion, automatic dependency
installation or retry. For shell-specific behavior use an explicit shell command,
or preferably an existing project script. A recipe is executable project data;
review it under the same authority as build scripts. It is not a sandbox and runs
with the caller's actual permissions. Creating config grants no new authority.

Commands receive these environment variables (values are absolute paths):

- `DOTCLAUDE_WORKTREE`: the registered target checkout.
- `DOTCLAUDE_MAIN`: the configured main checkout.
- `DOTCLAUDE_PROJECT`: the config directory.

Use the variables from the preparation script instead of embedding paths in argv
strings. Spaces in paths are preserved. Keep secrets out of the recipe; copy an
approved template or use the project's existing credential mechanism. A setup
command that affects shared state needs the project's existing coordination rules.

## Commands and results

All normal operations write one JSON result to stdout. Recipe output streams to
stderr. Success exits `0`; handled failures exit `2` with `ok: false`, `error`,
`message` and any known `path`. `--help` is human-readable.

- **create:** accepts a safe slug and optional `--base <ref>`; defaults to main's
  committed HEAD. Refuses occupied destinations/branches rather than reusing them.
  Runs setup once, required-path checks and verification, then returns registration,
  branch, HEAD, change inventory and `verification` (`passed` or `not_configured`).
- **status:** reports the current branch/HEAD, changes (including ignored files),
  locks and unfinished Git operations. Does not require or execute the recipe.
- **verify:** checks required paths and executes verification without setup. A
  branch/commit switch during checks fails. Empty verification is `not_configured`.
- **remove:** requires `--merged-into` naming a distinct local or remote integration
  branch that contains HEAD. Refuses dirty, ignored/untracked, locked or unfinished
  work and never uses force. It retains the branch and reports the integration
  commit used. It does not fetch, merge, push, prove publication or clean artifacts.

`status`, `verify` and `remove` require the absolute root of a registered linked
worktree of the configured repository. They cannot act on main or an arbitrary
lookalike folder. Detached linked worktrees can be inspected; removal still needs
integration evidence. Stop concurrent writers before removal: Git rechecks normal
dirt, but an ignored-file check is not an atomic lease against another process.

## Failure and migration

`recipe_required` means this project still has a hint-only setup. Review its
existing instructions and explicitly author the JSON recipe; never eval old YAML
hint strings. Existing guard exemptions are unaffected by adding the recipe.

`setup_failed`, `verify_failed`, `required_path_missing`, and `invalid_worktree`
after creation preserve the tree and evidence. Inspect the reported path. Correct
the recipe or environment; repeat only the operations whose effects are understood.
`verify` deliberately does not retry setup. Missing tools fail at their actual
step. A failed Git creation can also leave a branch or partial registration;
inspect Git state before another attempt. No automatic rollback removes work.

`hidden_index_entries` means Git flags can hide local edits. Inspect and resolve
`assume-unchanged` / `skip-worktree` entries before removal; status reports them.

`dirty_worktree` includes ignored build outputs, local configs and dependency
symlinks. Identify their ownership and whether they are disposable before cleanup.
Do not turn a failed removal into a force command. `unmerged_commits` requires
proper integration or an explicit separate decision about retaining the work.
