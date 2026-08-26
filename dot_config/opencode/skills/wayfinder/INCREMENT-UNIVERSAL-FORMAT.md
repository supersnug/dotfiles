# Increment Universal Format

This is Wayfinder's sole authoring and validation authority for source files under `docs/increments/`. An increment defines one delivery boundary: what outcome it adds, which feature slices produce it, what remains outside it, and how completion is demonstrated.

## Exact Structure

```markdown
# <Increment title>

## Outcome

## Feature Slices

## Boundaries

## Completion Proof
```

The file has exactly one descriptive H1 title and each listed H2 section exactly once in this order. H3 and deeper headings may organize a section. No other H1 or H2 headings are allowed. Increment files do not support custom extensions.

## Section Contract

### Outcome

State the single usable result this increment delivers and why that result is a coherent step. Describe product behavior, not an implementation plan.

### Feature Slices

Identify every feature contributing to the increment. Link its source file and state the exact subset of that feature delivered here. A feature may contribute more than one named slice, but deferred behavior must not appear as included.

### Boundaries

State the limits needed to prevent scope drift. Include explicit exclusions and deferrals. Mention prerequisites only when they constrain what the increment itself delivers; do not turn this into a general dependency inventory.

### Completion Proof

Describe the shortest observable end-to-end scenario proving the combined feature slices form a usable increment. Include essential quality conditions only when they determine whether that scenario is genuinely complete.

## Rules

- Keep detailed requirements, architecture, interfaces, data models, failure catalogs, and test plans out of the increment.
- Link known feature sources directly so selection does not depend on naming guesses.
- Make included and deferred behavior mutually consistent.
- Do not add placeholder content merely to lengthen a section.
