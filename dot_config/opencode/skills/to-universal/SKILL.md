---
name: to-universal
description: Generate docs/.generated from one docs/increments Markdown file, the complete PRD corpus as supplementary context, relevant docs/features files, user-supplied sources, and all docs/research files. Use when asked to expand, synthesize, or generate implementation documentation for a specific increment.
disable-model-invocation: true
---

# To Universal

Turn one explicit increment into a navigable, implementation-ready documentation tree. Before reading project sources, read the increment input-reading contract and three generated-output format authorities:

- [INCREMENT-UNIVERSAL-FORMAT.md](./INCREMENT-UNIVERSAL-FORMAT.md) for reading and validating the selected source increment.
- [GLOBAL-UNIVERSAL-FORMAT.md](./GLOBAL-UNIVERSAL-FORMAT.md) for `docs/.generated/UNIVERSAL.md`.
- [FEATURE-UNIVERSAL-FORMAT.md](./FEATURE-UNIVERSAL-FORMAT.md) for each feature directory's `UNIVERSAL.md`.
- [FEATURE-FILE-UNIVERSAL-FORMAT.md](./FEATURE-FILE-UNIVERSAL-FORMAT.md) for dynamically named implementation files and custom extensions.

The three generated-output formats are To Universal's sole authoring and validation authorities for their document types. The increment contract governs strict input recognition and extraction without authoring or editing the source increment. Source feature and research files have no prescribed format.

Before discovering PRD context, read and apply [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md). A present PRD means the validated root plus every recursively discovered detail member, never the root alone.

## Required Input

Require exactly one explicit Markdown path under `docs/increments/`.

- If no increment path was supplied, ask for one rather than choosing it.
- If multiple paths were supplied, ask the user to choose one.
- Validate the file against `INCREMENT-UNIVERSAL-FORMAT.md` before generating anything.
- Report missing, duplicate, extra, or out-of-order H1 and H2 headings. Do not rewrite the source increment to make it valid.

For every additional user-supplied source, resolve both input axes before discovery:

- `source` or `regular source` means authoritative `no`, supplementary `yes`;
- `low-priority source` means authoritative `no`, supplementary `no`;
- `authoritative source` means authoritative `yes`, supplementary `no` unless the user also marks it supplementary;
- `supplementary authoritative source`, or one path marked both authoritative and regular, means authoritative `yes`, supplementary `yes`.

If a supplied label does not determine both axes, ask for that source's classification before reading or generating. Reject contradictory axis values.

Planning and built-in authority paths are reserved and never enter classified additional-source sections:

- `docs/research/**/*.md` remains research corpus under root `Sources`, regardless of how the user labels it;
- `docs/features/**` remains source-feature input and may be read only through increment relevance;
- `docs/increments/**` remains source-increment provenance;
- `docs/.generated/**` remains reserved output. `docs/product-specification.md` and every `docs/prd/**/*.md` member remain reserved built-in supplementary generation context and are treated as authoritative later by Implement. No PRD member enters a classified additional-source section.

If the user attempts to classify a reserved path as an additional source, omit that classification, preserve its built-in role, and report the normalization. A reserved path may never appear in `Low-Priority Sources` or `Authoritative Sources`.

Before reading or linking any increment, feature, research, PRD, or additional-source path, normalize it against the project root. Require every declared file to exist as a regular file inside the project root. Reject symlink escapes, directory paths where a file is required, and paths that resolve outside the project. Collect and report all invalid paths before generation.

## Discover Sources

Read:

1. The selected increment.
2. The complete validated PRD corpus when its root exists. Reject an invalid or orphaned corpus rather than reading only a subset.
3. Every `*.md` file recursively under `docs/research/`, if that directory exists, recording the exact sorted path list used for this generation.
4. Every user-supplied source marked supplementary, whether authoritative or non-authoritative.
5. Only increment-relevant `*.md` files recursively under `docs/features/`.

All research and user-supplied supplementary sources are generation context for every relevant generated feature folder. They may support, explain, constrain, or challenge a claim, but may not add scope absent from the increment.

Do not read user-supplied non-supplementary sources. Link each one only in the root universal under the section selected by its authority axis.

Treat authority and supplementary use as independent input axes:

| Authoritative | Supplementary | Generation behavior    | Root section            |
| ------------- | ------------- | ---------------------- | ----------------------- |
| yes           | yes           | read and incorporate   | `Authoritative Sources` |
| yes           | no            | do not read; link only | `Authoritative Sources` |
| no            | yes           | read and incorporate   | `Low-Priority Sources`  |
| no            | no            | do not read; link only | `Low-Priority Sources`  |

The supplementary axis is generation-only metadata and must not appear in generated files. The authority axis is represented only by exclusive placement in `Low-Priority Sources` or `Authoritative Sources`. Root `Sources` contains only the selected increment and research corpus.

Include a feature when the increment links it, names behavior it owns, requires one of its contracts for the completion proof, or depends on it transitively for included behavior. Exclude features needed only by deferred behavior. Do not include a feature merely because it exists or appears in research.

If relevance remains materially ambiguous, show the proposed feature set and the reason for each uncertain inclusion, then ask before writing. Otherwise proceed without an approval pause.

## Synthesize

- The increment controls delivery scope and deferrals.
- The complete PRD corpus, when present, is built-in supplementary generation context. Read and incorporate every member where relevant, but do not let it widen the selected increment's scope or override the increment's explicit boundaries. Do not classify or link a member in any root source section. Its authoritative status belongs to the downstream Implement workflow, not To Universal's generation decisions.
- Feature sources control ownership, boundaries, and accepted product behavior within that scope.
- Research remains distinguishable from accepted requirements.
- Preserve source domain language.
- Do not invent behavior to fill a document or section.
- Put project and increment orientation in the root universal.
- Put feature ownership and navigation in the feature universal.
- Put implementation-ready specifications in dynamically named feature files.
- State unresolved source conflicts or missing decisions in the narrowest relevant implementation file.
- Summarize and link instead of copying long source passages.

## Plan the Tree

Create an internal manifest before writing. Record:

- Each selected feature source, its inclusion reason, and output slug.
- Four to nine cohesive implementation files for each feature, with a one-sentence responsibility for each.
- Any custom extensions and why they materially improve the owning file.
- Root-to-feature and feature-to-detail navigation links.
- User-supplied source paths, their authority and supplementary input-axis values, whether they may be read, and their exclusive generated root section.
- The exact sorted research-file path list read during this generation for root `Sources`.
- The exact sorted PRD corpus path list read as reserved built-in supplementary context.

If the user marks a source authoritative, link it only under `Authoritative Sources`. Generated files are reserved output and every PRD corpus member is reserved built-in supplementary context; neither appears in this section. If the user supplies either as an authoritative source, preserve its built-in role, omit the duplicate classification, and note the normalization in the final response. Abort on a missing authoritative path. Omit the section when no valid additional authority remains. Supplementary authoritative sources may be read and incorporated; non-supplementary authoritative sources are link-only. Both have identical generated placement.

If the user supplies a non-authoritative source, link it only under `Low-Priority Sources`. Generated files and every PRD corpus member retain their built-in roles and can never belong there; omit and report such invalid classifications. Abort on a missing path. Omit the section when no valid non-authoritative source remains. Regular supplementary sources may be read and incorporated; non-supplementary low-priority sources are link-only. Both have identical generated placement.

If the user specifies a regular supplementary source without marking it authoritative, record authority `no`, supplementary `yes`, read it, and link it only under `Low-Priority Sources`.

If the user specifies a supplementary authoritative source, or marks one path as both authoritative and regular supplementary, record authority `yes`, supplementary `yes`, read it, and link it only under `Authoritative Sources`.

A non-reserved source cannot be both supplementary and non-supplementary, or both authoritative and non-authoritative. If the user's labels create either contradiction, abort and report it during the internal manifest phase. Each valid additional path appears in exactly one classified root section.

Create feature slugs from paths below `docs/features/`: remove `.md` and join nested segments with `--`. For example, `docs/features/subjects/math.md` becomes `subjects--math/`. Stop on collisions.

Choose implementation files according to the feature's real concerns, such as domain rules, state transitions, persistence, authorization, provider integration, user interaction, recovery, accessibility, or testing. These are examples, not a fixed filename set. Do not create filler files.

## Generate Atomically

Treat `docs/.generated/` as replaceable generated output. Never modify source increment, feature, or research files.

1. Draft the complete output away from `docs/.generated/`.
2. Generate the root universal, each feature universal, and then each feature's implementation files.
3. Validate the entire draft.
4. Replace `docs/.generated/` only after every check passes.
5. Preserve the previous generated tree if drafting or validation fails.

The generated root contains only `UNIVERSAL.md` as a file plus one flat directory per selected feature. Each feature directory contains 5-10 Markdown files total: one `UNIVERSAL.md` and four to nine dynamically named files. Feature directories contain no nested directories.

## Validate by Type

Validate the source input and generated outputs against their owning local contracts:

- Source increment: exact input structure and extraction rules in `INCREMENT-UNIVERSAL-FORMAT.md`.
- Root universal: `GLOBAL-UNIVERSAL-FORMAT.md`.
- Feature universal: `FEATURE-UNIVERSAL-FORMAT.md`.
- Dynamic feature file: `FEATURE-FILE-UNIVERSAL-FORMAT.md`, including any extension block.

Also verify:

- Every selected feature maps to exactly one directory and every directory maps to a selected feature.
- All feature directories satisfy the file count and flat-tree rules.
- The root universal links exactly once to every feature universal.
- Every feature universal links exactly once to every dynamic file in its directory and back to the root universal.
- Every internal Markdown link resolves within the draft or to an existing source.
- Root `Sources` contains the source increment and exactly one link to every research file read during this generation, with no directory-only or user-supplied additional-source entry. User-supplied paths appear exactly once in the correct classified section.
- Source links make material claims traceable.
- All research informed every feature folder where relevant without widening scope.
- Generated content respects increment boundaries and deferrals.
- Only dynamic feature files use custom extensions.
- Every extension registry entry has exactly one matching H2 section in registry order, and every extension H2 was declared.
- No source file, including any PRD corpus member, changed during the run.

Fix generated-content failures and rerun the complete validation. Never weaken a format or omit required information merely to pass.

## Report

After success, report the selected increment, exact PRD corpus paths read or its absence, generated feature directories and file counts, custom extensions created or that none were needed, user-supplied paths placed in each classified root section, which inputs were read as supplementary during generation versus linked only, and confirmation that structure, links, traceability, and scope checks passed. Do not reproduce generated documents in chat.
