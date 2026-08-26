# Feature Universal Read Format

This is Implement's local read and validation authority for each `docs/.generated/<feature-slug>/UNIVERSAL.md`. It defines how to recognize and interpret an existing generated feature index. Implement never creates, repairs, or rewrites this file.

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

## Section Interpretation

### Feature Role

Read this as the stable product or system responsibility owned by the feature.

### Increment Contribution

Read this as the feature slice delivered by the selected increment. Do not widen it to broader source-feature behavior.

### Ownership and Boundaries

Use these responsibilities, exclusions, and handoffs when assigning implementation ownership and checking cross-feature behavior.

### Document Map

Require exactly one link to every dynamically named Markdown file in the directory. Every listed child must exist and every dynamic file must be listed.

### Relationships and Sources

Require a link back to `../UNIVERSAL.md`, generated dependency references, and source provenance relevant to the feature. Exact source links under forbidden directories may be checked for existence and regular-file type but never opened.

## Validation Rules

- The containing directory has 5-10 Markdown files total: this universal plus four to nine dynamic files.
- The directory is flat and contains no nested directories.
- Generated navigation links may be opened and must resolve inside `docs/.generated/`.
- Forbidden source links are existence-only and must not be opened, searched, globbed, or traversed through symlinks.
- Detailed requirements, designs, behavior, failures, and acceptance criteria belong to child files.
- Implement reports violations and stops; it never repairs generated output.
