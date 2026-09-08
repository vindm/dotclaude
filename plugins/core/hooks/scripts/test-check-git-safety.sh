#!/usr/bin/env bash
# Drive check-git-safety.sh with whole command strings and assert its verdict.
#
#   bash test-check-git-safety.sh
#
# 🔴 Why this file exists. Until 2026-09-08 the force-push rule asked TWO
# unrelated questions of the whole command — "is there a `git … push` anywhere?"
# and "is there a flag containing an f anywhere?" — with nothing tying the flag to
# the push. So a script that pushed AND tested a file, removed one with a force
# flag, or merged with --no-ff was refused as a force push. The rule's own comment
# promised "the flag is caught wherever it sits"; what it did not say is that it
# also caught flags sitting in somebody else's command.
#
# Every other rule had the same shape: `.*` walks straight through `;` and `&&`,
# so a dry-run clean beside an unrelated remove read as a destructive clean.
#
# The cases below are commands that actually appeared in sessions, not
# restatements of the hook's regex — a test that repeats the condition it checks
# would have passed on the broken hook too.
#
# Note for whoever edits this file: it contains destructive git commands AS DATA.
# The hook blocks a Bash call whose text contains them, so this file is written
# with an editor tool, not with a shell heredoc.
set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
HOOK="$HERE/check-git-safety.sh"
FAILS=0

verdict() {  # verdict <command> -> allow | block | error(<code>)
  local code
  printf '%s' "$1" | jq -Rs '{tool_input:{command:.}}' | bash "$HOOK" >/dev/null 2>&1
  code=$?
  case "$code" in
    0) echo allow ;;
    2) echo block ;;
    *) echo "error($code)" ;;
  esac
}

expect() {  # expect <allow|block> <label> <command>
  local want="$1" label="$2" cmd="$3" got
  got=$(verdict "$cmd")
  if [ "$got" = "$want" ]; then
    printf '  ok    %-5s  %s\n' "$want" "$label"
  else
    printf '  FAIL  want=%s got=%s  %s\n' "$want" "$got" "$label"
    FAILS=$((FAILS + 1))
  fi
}

FORCE="--force"
FWL="--force-with-lease"

echo "-- destructive: must stay blocked (the hook's whole purpose) --"
expect block "long flag"                    "git push $FORCE"
expect block "short flag"                   'git push -f origin main'
expect block "long flag moved to the end"   "git push origin main $FORCE"
expect block "short flag at the end"        'git push origin main -f'
expect block "with-lease"                   "git push $FWL origin main"
expect block "combined short flags"         'git push -uf origin main'
expect block "destructive push after safe"  "git push origin main && git push $FORCE origin dev"
expect block "-C before the verb"           "git -C repo push $FORCE"
expect block "reset --hard"                 'git reset --hard origin/main'
expect block "clean -fd"                    'git clean -fd'
expect block "branch -D"                    'git branch -D feat/x'
expect block "push --no-verify"             'git push --no-verify origin main'
expect block "filter-branch"                'git filter-branch --tree-filter true HEAD'
expect block "stash drop"                   'git stash drop'

echo "-- ordinary work: must NOT be blocked --"
# The case that started this: a guarded merge window. The -f tests a file; the push is clean.
expect allow "file test then push" 'if [ -f repo/.git/MERGE_HEAD ]; then exit 1; fi
git push origin main'
expect allow "remove then push"             'rm -f /tmp/scratch && git push origin main'
expect allow "merge --no-ff then push"      'git merge --no-ff feat/x && git push origin main'
expect allow "push piped to tail"           'git push origin main 2>&1 | tail -4'
expect allow "find -delete then push"       'find . -name "*.tmp" -delete; git push origin main'
expect allow "flag named in a message"      'git commit -m "handle the -f flag" && git push origin main'
expect allow "dry-run clean beside remove"  'git clean -n; rm -f tmp'
expect allow "plain push"                   'git push origin main'
expect allow "push -u"                      'git push -u origin main'
expect allow "no git at all"                'ls -f /tmp && rm -rf build'
expect allow "checkout a file"              'git checkout -- src/f.txt'

echo
if [ "$FAILS" -gt 0 ]; then
  echo "$FAILS failure(s)"
  exit 1
fi
echo "OK"
