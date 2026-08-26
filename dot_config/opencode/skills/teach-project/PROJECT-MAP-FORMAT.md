# PROJECT-MAP.md Format

`.learning/PROJECT-MAP.md` is the learner's shortest useful orientation to the current project. It links mental-model claims to concrete repository paths and distinguishes observed facts from uncertainty.

## Exact Structure

```markdown
# Project Map

## Purpose

## Start Here

## Runtime Shape

## Major Areas

## Key Workflows

## Data And State

## External Systems

## Verification
```

H3 and deeper headings may organize a section. Keep all listed H2 sections exactly once and in this order.

## Section Guidance

- **Purpose**: What the project does and for whom, linked to its authoritative product documentation when available.
- **Start Here**: The smallest set of entry points and documents a learner should inspect first.
- **Runtime Shape**: How the project starts and which major processes or environments exist.
- **Major Areas**: Responsibility boundaries and the paths that own them.
- **Key Workflows**: Important end-to-end behavior traced through concrete paths and symbols.
- **Data And State**: Authoritative stores, important state transitions, and ownership boundaries.
- **External Systems**: Dependencies and integrations that materially shape behavior.
- **Verification**: How tests, checks, logs, or other evidence establish correctness.

## Rules

- Link every major claim to repository paths.
- Prefer a useful map over exhaustive inventory.
- Label unresolved interpretations explicitly.
- Do not duplicate implementation documentation or paste large source excerpts.
- Update the map only when repository evidence or demonstrated learning supports the change.
