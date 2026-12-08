#!/usr/bin/env bash
# One verdict for both doors into assistant memory: the editor's
# (check-assistant-memory-write.sh) and the shell's (check-assistant-memory-bash-write.sh).
# Sourced, never run. The caller defines read_cfg <dotted.key> <default>.
#
#   memory_note_problem <note text>   # prints why the note may NOT live here; nothing if it may
#
# Two questions, in order:
#
# 1. Does the note declare why it may live here (`type` in memory.allowTypes or `scope` in
#    memory.allowScopes)? An undeclared note is project knowledge by default.
#
# 2. 🔴 Is the declaration true? It is a word the writer chose, and a declaration a check
#    accepts unread is a door painted on a wall. MEASURED on the project that asked for the
#    first question: a rule its product must obey («the worst a personal assistant can do is
#    show stale information; verify «not done» against the source») sat in memory for days as
#    `type: user`, because the person had said it; a rule of the engine's development sat there
#    the same way. Both passed, and no runtime and no other checkout could read either.
#    The check cannot decide what a note is about, but it can see when a note names the
#    product (memory.productTerms) and then require the writer to say, in the note, why it is
#    still about the person or needs no project (`not_product: <why>`). That turns a silent
#    misfiling into a sentence somebody has to write, at the moment the risk is present.
#    No productTerms configured: question 2 is not asked.

# A frontmatter value from the first 20 lines (indented `metadata:` keys included).
_memory_note_field() {  # <text> <key>
  printf '%s\n' "$1" | head -n 20 | sed -n "s/^[[:space:]]*$2:[[:space:]]*//p" | head -n 1
}

memory_note_problem() {
  local txt="$1" nt ns ok=0 t s allow_types allow_scopes terms hits np
  nt=$(_memory_note_field "$txt" type | tr -d '[:space:]')
  ns=$(_memory_note_field "$txt" scope | tr -d '[:space:]')
  allow_types=$(read_cfg memory.allowTypes "");   [ -z "$allow_types" ]  && allow_types="user"
  allow_scopes=$(read_cfg memory.allowScopes ""); [ -z "$allow_scopes" ] && allow_scopes="universal"
  while IFS= read -r t; do
    [ -n "$t" ] && [ -n "$nt" ] && [ "$nt" = "$t" ] && { ok=1; break; }
  done <<< "$allow_types"
  if [ "$ok" = "0" ]; then
    while IFS= read -r s; do
      [ -n "$s" ] && [ -n "$ns" ] && [ "$ns" = "$s" ] && { ok=1; break; }
    done <<< "$allow_scopes"
  fi
  if [ "$ok" = "0" ]; then
    printf 'declares type: %s, scope: %s; only %s (type) or %s (scope) may live here' \
      "${nt:-<none>}" "${ns:-<none>}" \
      "$(printf '%s' "$allow_types" | tr '\n' ',' | sed 's/,$//')" \
      "$(printf '%s' "$allow_scopes" | tr '\n' ',' | sed 's/,$//')"
    return 0
  fi

  terms=$(read_cfg memory.productTerms "")
  [ -z "$terms" ] && return 0
  # Case-folded in Python: a shell grep -i folds no Cyrillic under the C locale hooks run in.
  hits=$(MEMORY_TERMS="$terms" python3 -c '
import os, sys
text = sys.stdin.read().casefold()
terms = [t.strip() for t in os.environ["MEMORY_TERMS"].splitlines() if t.strip()]
print(", ".join(t for t in terms if t.casefold() in text))
' <<< "$txt" 2>/dev/null)
  [ -z "$hits" ] && return 0
  np=$(_memory_note_field "$txt" not_product)
  # A reason, not a token: twenty characters is a short sentence, and «x» or «n/a» is not one.
  [ "${#np}" -ge 20 ] && return 0
  printf 'declares type: %s, scope: %s, but names the product (%s) and does not say why it is not a rule the product must obey (`not_product:`)' \
    "${nt:-<none>}" "${ns:-<none>}" "$hits"
}
