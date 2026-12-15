---
name: knowledge-layers
description: "Use when executable behavior, approved requirements and descriptive documentation disagree, or when deciding where project knowledge belongs."
---

# Knowledge layers

Classify a source by its role, not its extension or directory.

| Role | What it establishes |
|---|---|
| Executable source and observed output | What the system currently does. Includes interpreted policies, prompts and configuration as well as conventional code. |
| Approved requirement and governing instructions | What the system should do and what changes are authorized. |
| Descriptive documentation | A map of the implementation; verify load-bearing claims against current executable sources. |
| Plan, proposal or historical record | Intended or past decisions; establish approval and currency before using them as today’s contract. |

When sources disagree, trace the relevant executable path and identify the
controlling requirement. A bug does not become correct because code implements
it. An unapproved proposal does not override current requirements. Report the
observed/required difference and resolve it within the authorized task; ask only
when authority or intent remains ambiguous.

After changing behavior, update its current descriptive documentation in the
same change, or explicitly mark the unresolved discrepancy. Changing a description
alone cannot change behavior; editing a policy interpreted by the runtime can,
and needs behavioral verification.

Keep reusable instructions in their canonical home. Prefer stable indexes for
navigation; use dated artifacts when they are the evidence a claim actually needs,
labeling their status. Read historical material when relevant and permitted; never
claim an archive is inaccessible unless the host actually enforces that policy.
Do not delete history or alter access settings as a side effect of reading it.
