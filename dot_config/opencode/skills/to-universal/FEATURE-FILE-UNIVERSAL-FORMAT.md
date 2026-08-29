# Feature File Universal Format

This is the sole format authority for dynamically named Markdown files under `docs/.generated/<feature-slug>/`. Each file is an implementation-ready specification for one cohesive concern. These are the only generated files that support custom extensions.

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

## Base Section Contract

### Objective

State the concrete implementation result this file owns, why it is a cohesive concern, and its boundary within the parent feature.

### Requirements

List observable obligations and governing constraints. Use stable identifiers when they improve cross-referencing. Do not present suggestions as requirements.

### Design

Define responsibilities, boundaries, chosen approach, and important tradeoffs. Include interfaces or data inline when they are simple; use a custom extension when they need a substantial dedicated contract.

### Behavior

Describe normal flows, state transitions, sequencing, and externally visible outcomes relevant to this concern. Do not restate requirements without adding behavioral precision.

### Failure Handling

Define relevant invalid states, edge cases, partial failures, concurrency concerns, and recovery behavior. Include only failures this concern must prevent, expose, or handle.

### Acceptance

Give executable scenarios and verification evidence that demonstrate the objective and requirements are satisfied. Include automated and manual checks only where each adds distinct evidence.

### References

Link generated dependencies and the exact PRD member, source increment, feature, and research files behind material claims. A PRD citation belongs here even though PRD members are reserved built-in context omitted from the generated root's source sections. Explain unresolved source conflicts instead of flattening them into certainty.

## Focus Rules

- Use a lowercase kebab-case filename describing the owned concern.
- Keep all base sections specific to that concern; do not fill them with generic project statements.
- Do not create a file that merely repeats its feature universal or another dynamic file.
- Do not omit a base section. If a concern cannot support meaningful content in every base section, repartition or combine it with another concern.

## Custom Extension Structure

When substantial project-specific information does not fit a base section cleanly, append this exact shape after `References`:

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

## Extension Rules

- `# Custom extensions` is the only permitted second H1 and follows the complete base structure.
- Declare every extension exactly once using its exact H2 heading text without the `##` marker.
- Give every declaration a concrete one-sentence purpose.
- Put matching H2 sections immediately after the registry and in registry order.
- Put no content between the registry and the first extension section.
- Use H3 or deeper headings inside extension content; undeclared H2 headings are invalid.
- Never repeat a base heading as an extension.
- Never create empty, speculative, cosmetic, or single-sentence extensions.
- Omit the entire extension block when it does not materially improve the specification.

Potential extensions include `Data Contract`, `State Model`, `Security Rules`, `Accessibility Matrix`, `Evaluation Corpus`, or `Migration Plan`. These are examples, not defaults; create others when the project would benefit.
