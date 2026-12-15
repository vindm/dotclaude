#!/usr/bin/env bash
# Block a Write/Edit that parks PROJECT knowledge in the assistant's own memory
# (~/.claude/projects/<slug>/memory/). That store is keyed by this machine's
# absolute project path — move or hand over the project and it is gone, silently.
# It is also invisible to the product's runtime, to every other checkout and to
# every teammate: knowledge parked there is a dependency nothing declares.
# Measured on the project that asked for this: 570 memory files, 76% about the
# engine, 0 of type `user`, and an index that had outgrown its load window.
#
# Config-driven & consumed as-is: reads the `memory:` block of the project's
# dotclaude.yml. NO-OP without a `homes:` list — a project that never opted in
# never feels it.
#
#   memory:
#     allowTypes:  [ user ]        # frontmatter `type:` values that MAY live here
#     allowScopes: [ universal ]   # frontmatter `scope:` values that MAY live here
#     exempt:      [ MEMORY.md ]   # basenames always writable (the index itself)
#     productTerms: [ Otto ]      # words naming the product: a note that names one must say
#                                  # in `not_product:` why it is not a rule the product obeys
#     homes:                       # shown in the block: where each kind goes instead
#       - "engine anti-patterns, traps -> .claude/dotclaude/code-anti-patterns.md"
#
# A note is allowed only when it DECLARES why it may live here (type or scope);
# an undeclared note is project knowledge by default — the recoverable side.
# The declaration is then checked against the note itself (_memory_note_check.sh).
#
# Wire as PreToolUse on "Write|Edit|NotebookEdit". Exit 0 = allow, 2 = block.

set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
proj="${CLAUDE_PROJECT_DIR:-$PWD}"
yml="$proj/dotclaude.yml"
reader="$HERE/_read_dotclaude_yml.py"

read_cfg() {  # <dotted.key> <default>
  if command -v python3 >/dev/null 2>&1 && [ -f "$reader" ]; then
    python3 "$reader" "$yml" "$1" "$2" 2>/dev/null || printf '%s' "$2"
  else
    printf '%s' "$2"
  fi
}

homes=$(read_cfg memory.homes "")
# No `memory.homes` -> this project hasn't opted in. Silent no-op.
[ -z "$homes" ] && exit 0

payload=$(cat)
f=$(printf '%s' "$payload" | jq -r '.tool_input.file_path // .tool_input.notebook_path // empty' 2>/dev/null || echo "")
[ -z "$f" ] && exit 0

# Only the assistant-memory store is policed.
case "$f" in
  */.claude/projects/*/memory/*) ;;
  *)
    # Host adapters may provide their native file-backed memory root.
    [ -n "${DOTCLAUDE_MEMORY_DIR:-}" ] || exit 0
    case "$f" in "$DOTCLAUDE_MEMORY_DIR"/*) ;; *) exit 0 ;; esac
    ;;
esac

# Escape hatch — create ONLY on the user's explicit ask; remove right after.
[ -f "$proj/.claude/.runtime/allow-memory-write" ] && exit 0

base=$(basename "$f")
exempt=$(read_cfg memory.exempt "")
[ -z "$exempt" ] && exempt="MEMORY.md"
while IFS= read -r e; do
  [ -n "$e" ] && [ "$base" = "$e" ] && exit 0
done <<EOF
$exempt
EOF

# The note as it will stand: a Write carries the content; an Edit is applied to what
# is on disk, so a term its new text brings in is judged too; a brand-new file reached
# by Edit has declared nothing.
tool=$(printf '%s' "$payload" | jq -r '.tool_name // empty' 2>/dev/null || echo "")
if [ "$tool" = "Write" ]; then
  note_txt=$(printf '%s' "$payload" | jq -r '.tool_input.content // empty' 2>/dev/null)
elif [ -f "$f" ]; then
  note_txt=$(printf '%s' "$payload" | python3 -c '
import json, sys
p = json.load(sys.stdin).get("tool_input") or {}
text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
old, new = p.get("old_string") or "", p.get("new_string") or ""
if old:
    text = text.replace(old, new) if p.get("replace_all") else text.replace(old, new, 1)
sys.stdout.write(text)
' "$f" 2>/dev/null || cat "$f" 2>/dev/null)
else
  note_txt=""
fi

. "$HERE/_memory_note_check.sh"
problem=$(memory_note_problem "$note_txt")
[ -z "$problem" ] && exit 0

homes_list=""
while IFS= read -r h; do
  [ -n "$h" ] && homes_list+="  - $h"$'\n'
done <<EOF
$homes
EOF
cat >&2 <<EOF
BLOCKED: project knowledge written to ASSISTANT MEMORY: $base
Assistant memory is keyed by this machine's absolute project path — it does not
move with the project and no runtime, checkout or teammate can read it. This note
$problem.
Put it in the project home it belongs to:
${homes_list}A rule the product must obey is not about the person even when the person said it.
A lesson that truly needs no project: add \`scope: universal\` to its frontmatter.
About the person you work with: \`type: user\` — or ~/.claude/CLAUDE.md.
Either one, when the note names the product: add \`not_product: <why it is still not a
rule the product must obey>\` to its frontmatter.
Legit memory write (user asked for it) — ask first, then:
  touch "\$CLAUDE_PROJECT_DIR/.claude/.runtime/allow-memory-write"   # remove right after
EOF
exit 2
