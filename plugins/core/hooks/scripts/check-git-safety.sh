#!/usr/bin/env bash
# Block destructive git operations regardless of flag POSITION.
# Prefix-based permission deny rules (e.g. deny a push with a force flag) are
# bypassable by reordering flags (the flag moved to the end of the line); this hook
# reads the whole command string, so the flag is caught wherever it sits.
#
# 🔴 …wherever it sits IN THE SAME COMMAND — the qualifier this hook lacked until
# 2026-09-08. The force-push rule ran TWO independent greps over the entire command:
# one asking "is there a `git … push` anywhere?", another asking "is there a flag
# containing an f anywhere?". Nothing tied the second to the first. And the flag
# pattern was wider than it looks — unanchored on the right, so it matched any flag
# with an f inside it. The other rules leaned on `.*`, which steps over `;` and `&&`
# without noticing.
#
# What that meant in practice: a script that pushed and ALSO tested a file, removed
# a temp file, or carried a commit message mentioning a flag was refused as a force
# push. It became the hook's most frequently seen behaviour, which is the real cost
# — a guard that cries wolf on ordinary work teaches people to route around it, and
# then it is not guarding anything.
#
# The fix is not a narrower regex but a smaller question. The command is split into
# the shell's own commands first, and every rule is asked of ONE command at a time,
# so a flag is only ever read as belonging to the verb it actually sits with.
# Both directions are held by test-check-git-safety.sh — the destructive forms stay
# blocked, the ordinary ones stay allowed.
#
# Fires on PreToolUse Bash matcher. Exit 2 = block; stderr is fed back to Claude.
set -euo pipefail
input=$(cat)
cmd=$(echo "$input" | jq -r '.tool_input.command // empty')
[[ -z "$cmd" ]] && exit 0

# Only inspect commands that actually invoke git.
echo "$cmd" | grep -qE '(^|[;&|[:space:]])git([[:space:]]|$)' || exit 0

block() {
  echo "⛔ Blocked destructive git: $1" >&2
  echo "   Command: $cmd" >&2
  echo "   If this is genuinely intended, run it yourself or ask the user to confirm." >&2
  exit 2
}

# One shell command per line: join backslash continuations first so a wrapped
# command stays whole, then cut on the separators the shell itself uses. Newlines
# already separate commands, so they need no cutting.
segments=$(printf '%s\n' "$cmd" \
  | awk '{ while (sub(/\\$/, "")) { if ((getline nxt) > 0) $0 = $0 " " nxt; else break } print }' \
  | tr ';|&' '\n\n\n')

# A force flag is the long form, the with-lease form, or a SHORT cluster containing
# f (-f, -uf, -fd, -xfd). What separates it from --no-ff and --fix is not where the
# f sits but the single dash: a short cluster is one dash followed by letters only,
# so a long flag can never be read as one.
FORCE_FLAG='(^|[[:space:]])(--force([^-[:alnum:]]|$)|--force-with-lease([[:space:]]|$)|-[A-Za-z]*f[A-Za-z]*([[:space:]]|$))'

has() { echo "$seg" | grep -qE "$1"; }
verb() { has "(^|[[:space:]])$1([[:space:]]|\$)"; }

while IFS= read -r seg; do
  # The verb and its flags must live in the same command as the git that runs them.
  has '(^|[[:space:]])git([[:space:]]|$)' || continue

  verb push          && has "$FORCE_FLAG"                        && block "force push"
  verb reset         && has '(^|[[:space:]])--hard([[:space:]]|$)' && block "git reset --hard"
  verb clean         && has "$FORCE_FLAG"                        && block "git clean -f"
  verb checkout      && has '(^|[[:space:]])--force([[:space:]]|$)' && block "git checkout --force"
  verb branch        && has '[[:space:]]-D([[:space:]]|$)'       && block "git branch -D (force delete)"
  verb filter-branch                                             && block "git filter-branch (history rewrite)"
  verb stash         && has '(^|[[:space:]])(drop|clear)([[:space:]]|$)' && block "git stash drop/clear"
  verb reflog        && has '(^|[[:space:]])expire([[:space:]]|$)' && block "git reflog expire"
  verb update-ref    && has '[[:space:]]-d([[:space:]]|$)'       && block "git update-ref -d"

  # --no-verify on commit or push skips the safety hooks.
  { verb commit || verb push; } && has '(^|[[:space:]])--no-verify([[:space:]]|$)' \
    && block "--no-verify (skips commit/push hooks)"
done <<< "$segments"

exit 0
