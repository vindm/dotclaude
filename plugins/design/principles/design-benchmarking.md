# Design benchmarking

Optional reference for [design setup](../skills/design/SKILL.md) when its quality
bar needs clarification. The setup skill owns the output contract: project
north-star and design-system references, consumed by shared roles. This reference
does not require another quality-bar skill, agent copies, or extra documents.

## Choose an observable comparison basis

Use the project's approved standards first. Concrete internal criteria and
verified examples can establish a quality bar without competitor apps. A vague
label such as "premium" needs clarification; a documented type scale, hierarchy,
interaction pattern, and captured exemplar provide something a reviewer can check.

When the user wants external benchmarks, record the relevant app or artifact,
version or observation date, and the specific property to compare. Do not invent
firsthand inspection or treat an app name alone as a reproducible standard.

Separate two dimensions where relevant:

- **Chrome:** typography, spacing, controls, materials, motion, and platform fit.
- **Domain:** how this kind of surface supports its task, including information
  hierarchy, navigation, empty/error states, and recovery.

Each dimension can use explicit project criteria, an inspected external example,
or applicable platform conventions. No fixed number of apps or table rows is
required. An external reference need not apply to every surface. When a dimension
has no adequate basis, state that limitation; do not invent a reference or claim
parity. Match ambition to the user's intent and implementation constraints.

## Record project data once

In the existing north-star home, record the intended experience, applicable
comparison dimensions, why they matter, rejected moves, and the evidence needed
before declaring the work done. Link concrete tokens, primitives, and approved
examples through the design-system reference. Preserve established canonical
homes; the document's usefulness, not its line count, determines completeness.

Ask only about unresolved choices that materially change the result. Reuse
provided preferences and evidence. If the project has no established quality bar,
the reviewer may state a platform-convention fallback; setup does not need to
manufacture benchmark preferences to let work proceed.

## Review the result

A reader should be able to identify the comparison basis, inspect its evidence,
and explain a concrete gap for the requested surface. Visual grades still need
captured or supplied screenshots. Do not claim that naming a reference makes a
subjective grade objective, or that writing criteria proves the UI meets them.

See the shared [UX audit role](../agents/ux-audit.md) for the runtime procedure.
