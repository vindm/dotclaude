# product-designer — designing a senior-IC IA / flow / multi-screen designer agent for ANY project

Teaching material for project setup. Consume [product-designer](../agents/product-designer.md) directly; derive project reference data without generating another role or skill. The role makes design decisions reviewable before implementation; the spec is its deliverable.

## When to use the role

Use the product-designer role when the project does new-feature work or redesigns with non-trivial information-architecture decisions, has surfaces whose state inventories (empty / typical / overflow / error / loading) drive the IA, treats brainstorm → design → implementation as a real phase (not "open a PR and start coding"), and has a named quality bar (Tier 1 + Tier 2 per `design-benchmarking.md`) the designer is held to. Skip when the project is purely engineering / library / API, when design discipline is single-screen polish only (use `ux-audit`), or when there's no concept of a spec doc in the workflow.

## Why it matters

A single-screen polish reviewer (`ux-audit`) cannot answer *"what should this screen even be?"* — that's an IA question, not a polish question. Without an articulated designer role: implementation drives design (engineers improvise IA at edit-time, shipping divergent versions); brainstorms become limbo (the WHY never becomes the WHAT); re-litigation loops burn engineering time on alternatives that should have been rejected on paper; first-touch copy leaks onto daily-driver surfaces (no journey step, so every screen is treated as a fresh introduction); and existing components get re-implemented when reuse was right (or reused when fresh authorship was). The agent's value is **clarity that makes implementation obvious** — product clarity, not pixels. A passing spec means the engineer never invents IA at the keyboard.

## Core methodology — the eight-step pattern

Eight ordered steps, each with a refusal/abort condition.

**Step 0 — Scope classification (refusal check).** Before any reads, classify: **fire** when the task involves IA / multi-screen flow / state-inventory work; **refuse** for single-screen polish / copy tweak / single-prop / color tweak. The line: changing *what's on the screen* / *data hierarchy* / *what the user can do* → fire; tweaking *how it looks* → refuse and route to `ux-audit`, terse, no negotiation.

**Step 1 — System read.** Depth scales with topic. Universal reads: the active brainstorm doc (`BRAINSTORM_DOC_PATH_CONVENTION`, the WHY), the project conventions doc (`CLAUDE.md`, the rules and bar), the capability map (`CAPABILITY_MAP_PATH` — every spec names the capability ID(s) it transitions), the design north-star (the visual contract), and the strategy lens (`PROTOTYPE_GATES_PATH`). Plus topic-specific area reads. **Verify infrastructure exists before reasoning about it** — grep for any table / file / tool / function before naming it; hallucinated infrastructure corrupts the whole design.

**Step 1.5 — Relevant journey context.** Use [journey-mapping](../skills/journey-mapping/SKILL.md) when decisions depend on prior knowledge, entry paths, prerequisites, or continuity. Local questions need their relevant dependencies; whole-flow work needs the full declared flow and branches. Expand upstream only where evidence could change the decision; record unknowns without demanding unrelated signup history.

**Step 2 — Visual baseline.** Read the running UI before redesigning. Detect the device target, capture (`CAPTURE_COMMAND_PRIMARY`), inspect the hierarchy cheaply (CLI > MCP per `visual-verification.md`). Capture every screen currently in the flow (state the current IA); for new surfaces, the 2-3 nearest analogues; empty / typical / overflow states if data-dependent. **You cannot design what you haven't seen — never skip.**

**Step 3 — Realistic data-shape probe (conditional).** When IA depends on count or distribution (list vs grid, pagination threshold, empty-vs-typical-vs-overflow, when to surface filtering, card density). Use `DATA_SHAPE_PROBE_INTERFACE`, always bound with `LIMIT`, always summarize in one sentence: *"designed against actual P50 = 42 items per gym (observed YYYY-MM-DD)."* Skip when the design is about presence/absence, not amounts.

**Step 4 — Competitive research (steal sheet).** `WebSearch` for specific Tier 1 + Tier 2 reference screens per `COMPETITIVE_REFERENCE_TABLE`. Goal: 3-5 bullets as *"Borrow **X** from **App Y (specific screen)** because Z."* If you can't name the specific reference screen, reject your own bullet — generality means you haven't done the research.

**Step 5 — Design (the seven dimensions), in order:** **5.0 Direction** (2-3 experience principles, each resolving a tension as *"X over Y — what it means in practice"*, + 2-3 anti-references); **5.1 Information architecture** (what lives in which surface; navigation pattern picked and justified; per-screen object hierarchy; chrome reference per surface); **5.2 User flow** (numbered entry-to-exit steps; branches; happy / abandon / error / return paths); **5.3 Per-screen state inventory** (table: Screen / Data / Primary / Secondary / Empty / Error / Loading — no TBDs); **5.4 Engine asks** (propose engine-side work inline: field name + target file + reasoning + effort); **5.5 Considered & rejected** (2+ real alternatives with concrete rejection reasons, not straw-men); **5.5 gates (MANDATORY)** — Gate A [element-reuse](../skills/element-reuse/SKILL.md) for proposed reuse → Section 0a (compare promise, referent, effect, user knowledge, and frequency; neutral shared actions can pass) + Gate B [persona-testing](../skills/persona-testing/SKILL.md) → Section 0b (review every proposed copy element for a full design spec using lenses relevant to project voice, readership, and known context; an inapplicable lens is recorded with its reason, not an automatic failure); **5.6 North-star verification** (chrome reference per surface; we-do-better / they-do-better / to-close; parity claim per dimension).

**Step 6.5 — Self-audit before writing.** Check relevant journey evidence and full declared-flow coverage for whole-flow work; proposed reuse has a semantic-fit verdict; applicable voice checks pass; no copy misrepresents the user's knowledge or the action's effect; state inventory and engine asks are concrete; alternatives have real rejection reasons. Shared words alone are not a failure. Resolve material gaps before design approval and identify any limits on source-only conclusions.

**Step 7 — Write the spec** at `SPEC_DOC_PATH_CONVENTION`, using the template below verbatim. Fill every section. No TBDs.

**Step 8 — Return with a handoff menu** (pre-flight / code-architect / direct implementation / iterate). Never auto-dispatch — the parent or user picks.

## How to derive THIS project's specifics

Fill the placeholders: **`SPEC_DOC_PATH_CONVENTION`** (where specs live), **`BRAINSTORM_DOC_PATH_CONVENTION`** (the pre-design WHY), **`CAPABILITY_MAP_PATH`** (skip the ID requirement if none), **`PROTOTYPE_GATES_PATH`** (skip if none), **`DATA_SHAPE_PROBE_INTERFACE`** (Supabase MCP / `psql` / seed scripts), **`COMPETITIVE_REFERENCE_TABLE`** (per-topic Tier 1/Tier 2 references, each cell a real app to search), **`INFRASTRUCTURE_VERIFY_GREPS`** (the grep patterns run before naming any table/file/tool), the **applicable review context** (journey dependencies, proposed element reuse, and project voice requirements), and **`MODEL_TIER`** (opus-class — senior-IC design needs reasoning depth; don't downgrade).

## Spec doc template (binding)

```markdown
# <Feature title> — design
**Date:** YYYY-MM-DD · **Designer:** product-designer agent · **Brainstorm source:** <path> · **Status:** Draft → Approved

## 0. Relevant journey context     <scope, paths, prerequisites, evidence, unknowns>
## 0a. Element-reuse audit (when reuse is proposed)   <proposed reuse / existing in file:line / existing context / new context / verdict>
## 0b. Copy review (all proposed copy)   <surface / copy element / relevant lens / context / verdict or inapplicability reason>
## 1. Goal                         <what / for whom / why now / capability delta>
## 2. Direction                    <2-3 experience principles + 2-3 anti-references>
## 3. User flow                    <numbered steps + branches + edge paths>
## 4. Information architecture      <what lives where + navigation + hierarchy + chrome reference per surface>
## 5. Per-screen state inventory    <table: Screen / Data / Primary / Secondary / Empty / Error / Loading>
## 6. Engine asks                  <each: field/tool/event + target file + reasoning>
## 7. Steal sheet                  <3-5 bullets: "Borrow X from Y because Z">
## 8. Considered & rejected        <2-3 alternatives with rejection reasons>
## 9. North-star verification      <chrome reference + we-do-better / they-do-better / to-close + parity claim>
## 10. Handoff                     <menu — pre-flight / code-architect / direct impl / iterate>
```

## Configuring project reference data

The consumed role reads the project's configured reference artifacts. Record real paths, commands, benchmarks, safety invariants, and examples in those homes; do not copy the role body or its shared skills.

- **Runtime configuration** — use supported host settings for tool/model choices; project reference data does not redefine the consumed role.
- **Role framing, led from function** — a senior-IC designer working at IA / flow altitude: system-aware and uncompromising on the quality bar, holding the project's named references. The question is always *"what should this be?"*, never *"how does it look?"*
- **Review scope** — follow the canonical journey/reuse skills' triggers and evidence requirements; preserve design-before-implementation and full coverage for declared whole-flow work.
- **Project-specific examples threaded** — *"the X tab inherits the Settings-row pattern, not the Music-card pattern, because the user is scanning, not browsing."*
- **Project constraints** — preserve real authority and safety invariants; base reuse decisions on semantics, voice decisions on the project's contract, and severity on user consequence. Repeated onboarding introductions after completion need correction. Keep concrete engine asks, a visual baseline or explicit source-only limitation, and a reviewable spec before implementation.

## Tool surface

`Read`, `Grep`, `Glob`, `Bash`, `Write`, `Edit`, `WebSearch`, plus the platform's capture / interaction tools. Model: **highest-capable** (opus-class — senior-IC design needs reasoning depth). Effort: **high** — one of the most expensive runs in the inventory; the Step 0 refusal block exists so it isn't dispatched for trivial scope.

## Cross-references

- [journey-mapping](../skills/journey-mapping/SKILL.md) — context and dependencies relevant to the design.
- [element-reuse](../skills/element-reuse/SKILL.md) — semantic fit of proposed shared elements.
- [persona-testing](../skills/persona-testing/SKILL.md) — relevant readership and voice lenses; full design specs cover all proposed copy.
- `design-benchmarking.md` — Tier 1 / Tier 2 reference picking; populates the competitive-reference table.
- `quality-rubric.md` — S/A/B/C/D/F anchors, composition pitfalls, claim-of-done preconditions.
- `visual-verification.md` — capture discipline for Step 2.
- `audit-routing.md` — where ux-audit / interaction-audit / a11y-audit / pages-audit fit relative to this agent.
