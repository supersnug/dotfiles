# Global Universal Read Format

This is Implement's local read and validation authority for `docs/.generated/UNIVERSAL.md`. It defines how to recognize the generated root, validate its structure, and extract source manifests. Implement never creates, repairs, or rewrites this file.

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

## Section Interpretation

### Project

Read this as a short description of the project, who or what it serves, and its central product idea. Do not infer unlisted implementation scope from summary prose.

### Increment

Read the selected source increment's identity, outcome, and boundaries. Implement may validate the exact linked target's existence and regular-file type but must never open, glob, search, or enumerate `docs/increments/`.

### Shared Constraints

Treat listed accepted cross-feature rules as requirements when they are consistent with the authoritative manifest.

### Feature Map

Require exactly one link to every child feature `UNIVERSAL.md`. Use this as the generated-tree navigation index, not as a substitute for reading every generated file.

### Sources

This section contains one source-increment provenance link and the exact individual research-file links persisted by To Universal for this generation. The source-increment link is an existence-only forbidden-source reference. Every listed `docs/research/` file belongs to Implement's supplementary manifest. Do not discover newer research files from the directory.

### Low-Priority Sources

When present, every listed project-relative path belongs to Implement's supplementary manifest. The original To Universal distinction between read-during-generation and link-only sources is intentionally not represented here.

### Authoritative Sources

When present, every listed project-relative path belongs to Implement's authoritative manifest. The original To Universal distinction between read-during-generation and link-only authorities is intentionally not represented here.

## Validation Rules

- The generated root contains no non-directory entry other than `UNIVERSAL.md`.
- Every feature-map link resolves to one selected feature universal.
- Every exact source path exists and remains inside the project root.
- `Sources` contains exactly one increment link and zero or more individual `docs/research/` file links; no other path type is valid there.
- Never follow a symlink or path escape into a forbidden source.
- Paths listed in `Low-Priority Sources` and `Authoritative Sources` must be regular files in allowed directories, must not overlap, and must not point to `docs/product-specification.md`, anything under `docs/prd/`, generated files, or anything under `docs/features/`, `docs/increments/`, or `docs/research/`.
- Implement reports structural or manifest errors and stops; it never repairs generated output.
