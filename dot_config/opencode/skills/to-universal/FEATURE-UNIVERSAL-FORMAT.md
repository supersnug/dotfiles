# Feature Universal Format

This is the sole format authority for each `docs/.generated/<feature-slug>/UNIVERSAL.md`. The file summarizes one feature's ownership in the selected increment and indexes the implementation specifications in its directory.

## Exact Structure

```markdown
# <Feature title>

## Feature Role

## Increment Contribution

## Ownership and Boundaries

## Document Map

## Relationships and Sources
```

The file has exactly one descriptive H1 title and each listed H2 section exactly once in this order. H3 and deeper headings may organize a section. No other H1 or H2 headings are allowed. Feature universals do not support custom extensions.

## Section Contract

### Feature Role

State what this feature owns in the product and the user or system outcome it exists to provide. Keep this stable enough to remain meaningful outside the selected increment.

### Increment Contribution

Describe only the feature slice delivered by the selected increment. Distinguish it from broader behavior in the source feature.

### Ownership and Boundaries

Name the responsibilities this feature owns, what it explicitly does not own, and where it hands work or authority to another selected feature. Do not duplicate implementation details from child files.

### Document Map

Link exactly once to every dynamically named Markdown file in this directory. Give each link a one-sentence description of the cohesive implementation concern that file owns.

### Relationships and Sources

Link back to `../UNIVERSAL.md`, identify the source feature, name generated feature dependencies, and cite relevant research. Summarize how research affects this feature rather than copying it wholesale.

## Rules

- The containing directory has 5-10 Markdown files total: this universal plus four to nine dynamic files.
- The directory is flat and contains no nested directories.
- Use the source feature for broad ownership and the increment for the delivered slice.
- Leave detailed requirements, designs, behavior, failures, and acceptance criteria to child files.
