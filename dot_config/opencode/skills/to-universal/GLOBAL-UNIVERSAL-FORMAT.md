# Global Universal Format

This is the sole format authority for `docs/.generated/UNIVERSAL.md`. The file is the entry point to one generated increment tree. It explains the project briefly, identifies the selected increment, records only shared constraints, and points to each feature directory.

## Exact Structure

```markdown
# <Project name>: <Increment name>

## Project

## Increment

## Shared Constraints

## Feature Map

## Sources

[## Low-Priority Sources]

[## Authoritative Sources]
```

The file has exactly one descriptive H1 title. The five unbracketed H2 sections appear exactly once in the listed order. The two bracketed H2 sections are optional, appear at most once, and when present follow `Sources` in the listed relative order. H3 and deeper headings may organize a section. No other H1 or H2 headings are allowed. The global universal does not support custom extensions.

## Section Contract

### Project

Define what the project is, who or what it serves, and its central product idea in one short passage. Do not summarize every capability, architecture decision, or project document.

### Increment

Name and link the selected source increment. Summarize its outcome and boundaries without reproducing its feature slices or completion proof.

### Shared Constraints

List only accepted rules that materially govern multiple selected features. Omit feature-local constraints. If no additional cross-feature constraint exists, say so concisely rather than importing generic best practices.

### Feature Map

Link exactly once to every child feature `UNIVERSAL.md`. For each, give one sentence describing its contribution to this increment. This is the primary navigation index for the generated tree.

### Sources

Link only the source increment and every individual research file read during this generation. The research links are the exact persisted corpus manifest, not a directory summary. Do not list user-supplied supplementary or authoritative sources here; those belong exclusively to the optional classified sections below. Do not list any member of the PRD corpus or generated files.

### Low-Priority Sources

List every user-supplied non-authoritative source with a project-relative path, whether To Universal read it as supplementary context or only linked it as a non-supplementary low-priority source. Do not expose that supplementary distinction in generated output. Do not list any PRD corpus member, generated file, research corpus, source increment, or source the user did not specify. Omit this H2 section when no valid non-authoritative source exists.

### Authoritative Sources

List every user-supplied authoritative source with a project-relative path, whether To Universal read it as supplementary context or only linked it. Do not expose that supplementary distinction in generated output. Do not list any PRD corpus member, generated file, or source the user did not specify. Omit this H2 section when no valid additional authority exists.

## Rules

- Keep feature requirements and implementation designs in child directories.
- Do not link directly to dynamic feature files; their feature universal owns that navigation.
- Research may support or constrain the summary but may not widen increment scope.
- The `.generated` root may contain no other non-directory entry.
