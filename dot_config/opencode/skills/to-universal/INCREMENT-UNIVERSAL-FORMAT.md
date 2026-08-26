# Increment Universal Format

This is To Universal's local read and validation contract for the one explicit source file selected under `docs/increments/`. To Universal reads but never edits the increment. The exact structure lets it extract delivery scope without loading Wayfinder's authoring authority.

## Exact Structure

```markdown
# <Increment title>

## Outcome

## Feature Slices

## Boundaries

## Completion Proof
```

The file has exactly one descriptive H1 title and each listed H2 section exactly once in this order. H3 and deeper headings may organize a section. No other H1 or H2 headings are allowed. Increment files do not support custom extensions.

## Reading Contract

### Outcome

Read the single usable result and coherent delivery step. Reject an outcome that is missing, placeholder-only, or expressed only as implementation activity.

### Feature Slices

Extract every contributing feature link and its included slice. Keep deferred behavior out of generated scope. Report missing links or ambiguous included behavior instead of guessing.

### Boundaries

Extract exclusions, deferrals, and delivery-limiting prerequisites. These boundaries constrain all generated files.

### Completion Proof

Extract the shortest observable end-to-end proof and essential quality conditions. Use them to check generated acceptance coverage without inventing additional completion criteria.

## Validation Rules

- Reject missing, duplicate, extra, or out-of-order H1/H2 headings.
- Reject unresolved contradictions between included and deferred behavior.
- Require direct feature links sufficient to discover the selected feature sources.
- Treat detailed implementation content as source noise rather than permission to widen generated scope.
- Never rewrite the increment to make it valid.
