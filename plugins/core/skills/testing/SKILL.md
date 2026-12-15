---
name: testing
description: "Use to set up or update a project’s test-risk priorities. Records user intent for the shared test-architect; does not run a coverage audit or install a new runner."
---

# Test-risk setup

Output a focused `.claude/dotclaude/test-risk-model.md` and its
`dotclaude.yml` `artifacts.test-risk-model` path, respecting existing configured
homes. The shared test-architect owns audit/design/implementation methodology;
keep its role and hooks shared rather than generating project copies.

## Establish the current shape

Read governing project instructions, existing risk artifact and the actual test
runner/config. Discover relevant source/test directories and CI gates. Inspect
shared test helpers and examples of real tests; infer the framework from manifests
rather than asking the user to repeat it.

Count the complete admitted file inventory before showing a sample. For common
source extensions, this example reports candidate test files, not test cases,
coverage, or proof that every source file is tested:

```python
from pathlib import Path
import os
import re
skip = {".git", "node_modules", ".venv", "venv", "vendor", "dist", "build"}
extensions = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".swift", ".kt"}
tests = []
for directory, dirs, files in os.walk("."):
    dirs[:] = sorted(d for d in dirs if d not in skip)
    parts = set(Path(directory).parts)
    for name in sorted(files):
        if Path(name).suffix not in extensions:
            continue
        named = name.startswith("test_") or re.search(r"(?:[._](?:test|spec))\.", name)
        if named or parts.intersection({"tests", "test", "spec", "__tests__"}):
            tests.append(str(Path(directory) / name))
print({"candidate_test_files": len(tests), "sample": tests[:50], "excluded_dirs": sorted(skip)})
```

Adapt classification to the project and state blind spots: in-file Rust tests,
nonstandard names and helpers/fixtures can change the interpretation. Use the
runner’s collection or actual coverage data when the question needs those units.
Bound history searches to the relevant domain; inspect actual fixes when they
help identify a gap rather than running all-history churn statistics by default.

## Record the missing intent

Ask only what evidence and prior conversation cannot tell you: the user’s highest
risk, why it matters, current coverage posture, and desired testing depth. The
relevant section of [interview.md](interview.md) offers prompts when needed.
Do not invent user priorities. Distinguish observed coverage from a stated
preference; label an uncertain priority evolving rather than padding it.

Use this compact artifact shape, omitting fields that carry no information:

```markdown
# Test risk model
Coverage posture: <as-we-go / backlog / evolving>
Testing depth: <current and desired, if different>

## Priorities
1. <risk the user identified>
   - Why: <consequence in the user’s terms>
   - Where: <verified source area, if known>
```

Preserve the project’s runner and risk decisions. Do not copy generic risk tiers,
coverage tables or the shared reviewer procedure into the artifact.

## Apply and verify

Prepare the artifact and config diff, resolve unclear intent, and apply within
existing authorization. Ask for approval only when these concrete changes are not
already authorized. Merge unrelated config keys unchanged. Verify the configured
path resolves and the shared consumer can find the stated priority. Report the
new priorities and evidence limits; do not claim an audit or tests ran from setup
alone. Follow project commit/delivery rules.
