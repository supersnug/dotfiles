# PRD Corpus Contract

The project requirements document (PRD) has one of two valid layouts.

## Monolithic Layout

`docs/product-specification.md` contains the complete product specification. `docs/prd/` is absent or contains no Markdown files.

This layout remains valid for small and medium products. No workflow may require migration merely for consistency.

## Split Layout

`docs/product-specification.md` is the required root and every regular Markdown file recursively under `docs/prd/` is a detail member of the same PRD.

The root contains only product-wide material:

- product purpose, users, problems, and outcomes;
- system-wide principles, boundaries, constraints, and non-goals;
- a navigation entry for every detail member; and
- an outcome-level roadmap describing major product stages, dependencies, and intended outcomes.

The root does not contain domain-level requirement detail, implementation design, task sequencing, delivery increments, or low-level project plans.

Each detail member owns one stable product domain or bounded capability. It contains that area's accepted product behavior, rules, states, failure expectations, constraints, and acceptance boundaries. Detail members do not become implementation plans and do not replace delivery-oriented files under `docs/features/`.

## Membership And Validation

Discover the corpus from the project root. Do not rely only on links encountered while reading.

1. Require `docs/product-specification.md` to exist as a regular file for either valid layout.
2. Recursively enumerate `docs/prd/**/*.md` in deterministic project-relative path order.
3. Resolve the root and every detail member against the project root. Reject symlink escapes, paths outside the project, non-files, and non-Markdown detail members presented as PRD content.
4. In a split layout, require the root to link to every discovered detail member exactly once using a resolvable project-relative Markdown link.
5. Reject root links to missing detail members and reject discovered detail members not linked by the root.
6. Treat a present `docs/prd/` detail corpus without the root as an invalid orphan corpus, not as a valid PRD.
7. Treat duplicate domain ownership, materially conflicting requirements, and incompatible root/detail claims as blocking conflicts. No member silently overrides another.

The root and every valid detail member form one co-authoritative PRD. "Read the PRD," "complete PRD," and "PRD corpus" all mean the root plus every discovered detail member. Report exact member paths and requirement locations when citing, changing, or finding a conflict.

## Authoring And Revision

Brainstorming and Brownfield may propose the split layout when stable product domains make one complete root unwieldy. Size is a product-complexity judgment, not a fixed line threshold.

Before splitting, merging, adding, renaming, moving, or deleting PRD members:

1. Present a manifest with every proposed path and its product responsibility.
2. Explain why the monolithic or split layout fits the product.
3. Obtain explicit user approval for that manifest.

Preserve accepted content outside the approved revision. Draft and review the complete PRD tree together, then apply it atomically enough that readers never receive an intentionally half-migrated layout. Validate navigation, membership, domain ownership, terminology, authority conflicts, and acceptance coverage across the whole tree.

`docs/product-specification.md` remains the canonical PRD entry point in both layouts. `docs/prd/` is never a second specification.
