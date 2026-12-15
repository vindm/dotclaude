---
name: design
description: "Set up or update a project’s design north-star and design-system reference from its actual surfaces and the user’s quality and voice preferences."
---

# Design setup

Write the project-specific intent that the installed design audits consume.
Output two focused artifacts, using their existing homes when configured:
`.claude/rules/design-north-star.md` and `.claude/rules/design-system.md`.
Keep the plugin’s audit roles and process skills shared; do not generate copies.
An ordinary UI change or audit is not a request to run setup again.

## Establish the scope

1. Read governing project instructions. Inventory existing design docs and the
   relevant UI/code structure before opening whole directories. Choose fresh
   setup, targeted update, or already complete from the actual missing information.
   Preserve existing decisions and unrelated content.
2. Inspect the relevant platform manifests, token/theme source, representative
   primitives, routes and copy sources. Derive capture, generation and verification
   commands from existing tooling. Trace one token from source to use where needed.
3. Count the complete admitted inventory separately from displayed samples. For
   a file-routed app, this example counts matching source files; explicit routers
   and dynamically generated routes require inspecting their declarations too:

```python
from pathlib import Path
root = Path(".")
skip = {".git", "node_modules", ".venv", "venv", "vendor", "dist", "build"}
names = {"page.tsx", "page.jsx", "+page.svelte", "index.tsx"}
import os
routes = []
for directory, dirs, files in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d not in skip)
    routes.extend(str(Path(directory) / n) for n in sorted(files) if n in names)
print({"route_files": len(routes), "sample": routes[:20], "excluded_dirs": sorted(skip)})
```

Adapt names to the detected router; do not describe a file count as total runtime
routes or an incomplete sample as a full count.

## Resolve the missing intent

Ask only for choices the project and prior conversation do not establish: audience,
quality references with the dimension each illustrates, voice, constraints and
acceptance target. Use the relevant section of [interview.md](interview.md) when
more guidance is needed; there is no fixed question count or mandatory full interview.
Do not invent a benchmark or past bug to fill a template. Inspect relevant fix
history when it can ground an actual unresolved failure mode, rather than mining
all history on every update. Mark inferred preferences separately from user choices.

## Artifact contract

**North-star** answers: who uses the surface and for what; what good means through
specific comparison dimensions or established project standards; voice and applicable
banned phrases; accessibility target; important surface differences; and real
project-specific failure modes. Include a concrete demo/acceptance criterion and
visual verification requirements appropriate to the surface. Preserve the project’s
existing quality bar. State unknowns or deliberate omissions without padding.

**Design-system reference** locates authoritative tokens, primitives, styling APIs
and generation commands. Record meaningful semantic roles, state/status vocabulary,
surface hierarchy, motion/reduced-motion and platform/i18n constraints where they
exist. Add evidenced library pitfalls. Point to the north-star for shared values;
do not duplicate its rubric or copy the generic audit procedure. Paths and example
uses must be from this project, with enough context for a reviewer to use them.

Each fact has one home. There is no minimum line count, fixed number of historical
bugs or required empty section. Judge the documents by whether an engineer can
find the right source and make the intended decision. A missing applicable rule
is a gap; a shorter document is not one.

For an unresolved benchmark question, consult `../../principles/design-benchmarking.md`.
For a complex existing token system needing a fuller reference structure, consult
`../../principles/design-system-reference-skill.md` for applicable sections only.
The complete runtime audit methodologies are not prerequisites to writing these
artifacts. Run a specialized audit separately when that is in the user’s scope.

## Apply and verify

Show the concrete artifacts/diff and resolve any outstanding intent. Existing
clear authorization for these exact changes is sufficient; do not ask the same
permission again. Merge into existing documents and preserve unrelated config.
Hook installation is a separate explicit choice: use the shipped template for a
confirmed token source/platform need, inspect its actual verdict on a fixture, and
verify host registration/trust before claiming it is active. Do not change models,
permissions or hooks merely because a UI exists.

Verify that source paths resolve and commands correspond to the project. Exercise
one representative consumer question: which primitive/token should a changed
surface use, and which quality requirement controls it? Report what was written,
what was verified and remaining unknowns. Commit/deliver according to project rules
and authorization; a source edit is not proof an installed plugin or hook changed.
