# Feature File Universal Read Format

This is Implement's local read and validation authority for dynamically named Markdown files under `docs/.generated/<feature-slug>/`. It defines how to recognize and interpret an existing implementation-ready concern specification. Implement never creates, repairs, or rewrites this file.

## Exact Base Structure

```markdown
# <Focused concern title>

## Objective

## Requirements

## Design

## Behavior

## Failure Handling

## Acceptance

## References
```

The file has one descriptive H1 document title and each listed base H2 section exactly once in this order. H3 and deeper headings may organize a base section. No other base H2 headings are allowed.

## Base Section Interpretation

### Objective

Read the concrete implementation result, cohesive concern, and boundary owned by this file.

### Requirements

Treat observable obligations and governing constraints as implementation requirements. Preserve stable identifiers.

### Design

Read responsibilities, boundaries, chosen approach, interfaces, data contracts, and tradeoffs as the intended implementation design unless another authoritative source materially conflicts.

### Behavior

Read normal flows, state transitions, sequencing, and externally visible outcomes as required behavior.

### Failure Handling

Read invalid states, edge cases, partial failures, concurrency concerns, and recovery behavior as required failure contracts.

### Acceptance

Use executable scenarios and verification evidence as authority-derived seams for implementation and testing.

### References

Resolve generated dependencies normally. Check exact forbidden source paths only for existence and regular-file type; never open, search, glob, or follow symlinks into forbidden directories. Read allowed authoritative and supplementary references according to the complete manifests built by Implement from the root universal plus the independently validated built-in PRD corpus.

## Focus Validation

- The filename is lowercase kebab-case and describes one cohesive concern.
- Base sections remain specific to that concern and do not merely duplicate another generated file.
- Every base section is present and non-placeholder.

## Custom Extension Structure

When the file contains substantial project-specific information after `References`, require this exact shape:

```markdown
# Custom extensions

| Section             | Purpose                                                            |
| ------------------- | ------------------------------------------------------------------ |
| `Domain Invariants` | Collect rules that must remain true across every state transition. |
| `Decision Table`    | Resolve combinations of inputs that prose would make ambiguous.    |

## Domain Invariants

<Content matching the declared purpose.>

## Decision Table

<Content matching the declared purpose.>
```

The table immediately after `# Custom extensions` is the extension registry.

## Extension Validation

- `# Custom extensions` is the only permitted second H1 and follows the complete base structure.
- Every extension is declared exactly once with its exact H2 heading text and a concrete purpose.
- Matching H2 sections immediately follow the registry in registry order.
- No content appears between the registry and first extension section.
- Extension content uses H3 or deeper headings; undeclared H2 headings are invalid.
- Base headings cannot be repeated as extensions.
- Empty, speculative, cosmetic, or single-sentence extensions are invalid.
- Implement reports violations and stops; it never repairs generated output.
