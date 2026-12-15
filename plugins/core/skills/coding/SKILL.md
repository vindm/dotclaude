---
name: coding
description: "Use to set up or update project-specific coding failure modes and file-size policy for the shared code-review role."
---

# Coding discipline setup

Produce the project’s bug-class artifact and configuration, not a copy of the
shared reviewer, rule or hook. Resolve existing artifact homes from `dotclaude.yml`;
otherwise use `.claude/dotclaude/code-anti-patterns.md`.

## Derive the project facts

Read governing instructions and existing artifact first. Inspect manifests,
source organization and relevant lint/build rules. Measure the complete admitted
source-file size distribution before showing largest-file examples; exclude
vendored/generated data explicitly. A top-20 sample cannot establish a percentile.
Calibrate a useful warning/ceiling from healthy cohesive files and project intent,
not from the largest outlier or a universal stack default.

Inspect relevant recent fixes/reverts and their actual diffs to establish recurring
failure shapes. Start with already-recorded project failures and the affected
areas; expand history when they leave a material gap. File churn is a navigation
signal, not evidence of a bug. Each proposed entry needs a concrete project example.

Ask only for unresolved preferences and experience: size policy, known expensive
bugs, conventions absent from source, or review register. Reuse prior answers.
[interview.md](interview.md) contains optional prompts by topic; do not run a fixed
interview when the needed intent is already known.

## Write a small, usable artifact

```markdown
# Code anti-patterns

## <failure shape>
- Shape: <what goes wrong and its consequence>
- Seen in: <real source path and line, with commit when available>
- Watch for: <observable trigger or searchable pattern, where useful>
```

Keep only distinctive applicable project failure modes. A young project can have
few or none; do not fill a quota with generic advice. Put explanatory history in
its existing evidence home. Retire stale entries or point to the check that now
covers them; do not grow this routinely-loaded artifact as a session diary.

Merge `fileSize.ceiling`, `fileSize.warn`, necessary exemption globs and
`artifacts.code-anti-patterns` into `dotclaude.yml`, preserving unrelated settings.
A threshold is a maintainability signal. Generated or data catalogs may be exempt;
exemptions must reflect their role, not conceal unwieldy logic.

## Apply and verify

Present concrete entries and the config diff; resolve remaining intent and honor
existing authorization without another identical approval gate. Verify source
references and configuration resolution, and walk one representative changed-code
question through the artifact. The shared code-review role still owns its method
and report. Explain the choices, omissions and verification limits; follow project
commit/delivery rules.

For an unresolved artifact/consumer integration question, consult
`../../docs/artifact-contract.md`; it is not an additional mandatory setup pass.
