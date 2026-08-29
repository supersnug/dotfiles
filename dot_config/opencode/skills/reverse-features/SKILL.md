---
name: reverse-features
description: Generate or reconcile docs/features files from behavior implemented in an existing codebase. Use only when explicitly invoked to reverse-document selected or whole-project features from code rather than PRD ideas.
disable-model-invocation: true
---

# Reverse Features

Recover durable feature documentation from an existing codebase. This is the reverse of feature planning: implementation evidence determines what is documented, while a PRD and other prose provide terminology and conflict context but may not add unimplemented behavior.

Do not invoke `/grilling`, Brownfield, Brainstorming, Wayfinder, To Universal, or another follow-on workflow. Do not implement or repair product code. End after the approved `docs/features/` changes have been reviewed.

<HARD-GATE>
Do not write or modify any feature file until the user has approved the documentation scope and the proposed feature-to-file manifest. Abort without changing feature files when source evidence contains a material behavioral conflict that cannot be represented as one coherent implemented feature.
</HARD-GATE>

## Process

1. **Inspect the repository** - learn its product surfaces, structure, conventions, evidence sources, and existing feature documentation.
2. **Propose scope** - infer a coherent documentation scope from the request and repository, or evaluate the user's explicit or whole-project scope.
3. **Confirm scope** - explain inclusions, exclusions, and any recommended narrowing or widening; require explicit approval.
4. **Recover implemented features** - trace user-visible and system behavior through code, tests, interfaces, configuration, persistence, permissions, integrations, and failure paths.
5. **Check existing feature files and conflicts** - determine whether proposed changes are new, safely reconcilable, replaceable by explicit request, or blocked by contradictory evidence.
6. **Confirm the manifest** - present proposed feature paths, responsibilities, evidence, existing-file treatment, and known uncertainties; require explicit approval.
7. **Write atomically** - create or update only approved files under `docs/features/` while preserving unrelated files.
8. **Self-review** - validate evidence, boundaries, links, terminology, coverage, and absence of invented behavior.
9. **Report and stop** - summarize changed files, evidence limits, and validation without invoking a follow-on workflow.

## Scope Contract

The user may name an explicit subsystem or path scope, request the whole project, or leave scope implicit. In every case, inspect enough repository context to judge whether the scope forms useful feature boundaries.

- For implicit scope, infer and propose the smallest coherent feature set that satisfies the request.
- For explicit scope, preserve the user's intent but recommend widening or narrowing when the boundary would split one feature, combine independent products, omit required behavior, or produce an impractically broad inventory.
- For whole-project scope, estimate the product surfaces and feature count before approval. Recommend staged scopes when one pass would be too broad to investigate reliably.
- Never silently alter a user-supplied scope.
- Always present the proposed scope and obtain explicit approval before deep recovery or writing.

Scope is behavioral, not merely a directory list. Read dependencies outside the approved paths when needed to understand in-scope behavior, but do not document those dependencies as separate features unless the approved scope includes them.

## Evidence Rules

Feature files document implemented behavior. Use evidence in this order, while reporting material disagreements rather than mechanically choosing a winner:

1. Observed behavior from safe, reproducible execution.
2. Active implementation paths and externally visible contracts.
3. Executable tests that exercise those paths.
4. Schemas, configuration, fixtures, and generated interfaces.
5. Current operational or product documentation.
6. The complete validated PRD corpus rooted at `docs/product-specification.md`, roadmaps, and planning prose.

When PRD context is relevant, read [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md), validate and read the complete corpus rather than sampling the root, and cite exact member paths for terminology or conflict context. Every PRD member retains the same low evidence rank. Lower-ranked evidence can clarify higher-ranked evidence but cannot introduce behavior absent from implementation. Tests may be stale or may specify behavior the product no longer completes; code may be dead or unreachable; a PRD may describe a future target. Trace reachability and distinguish confirmed, conditional, inferred, and unknown behavior.

Inspect normal behavior plus authorization, state transitions, persistence, configuration variants, provider boundaries, error handling, recovery, accessibility, and operational constraints where relevant. Do not document internal helpers as features unless they own a stable behavior meaningful to users, operators, integrators, or another product surface.

## Conflict And Existing-File Rules

A **material conflict** exists when credible evidence supports incompatible current behavior and investigation cannot establish which behavior the running product implements. Examples include two active paths enforcing different domain rules, tests contradicting reachable implementation, or an existing feature file asserting behavior incompatible with confirmed code where reconciliation would silently change its accepted meaning.

When a material conflict exists:

1. Abort before changing any feature file.
2. Report the conflicting claims, exact evidence paths, affected proposed feature, and investigation already performed.
3. State what decision or runtime evidence would resolve it.

Do not encode one side as fact, average the claims, or hide the conflict in vague wording.

If overlapping files already exist under `docs/features/` and no material conflict exists, warn the user before writing and identify each proposed treatment:

- **Reconcile and preserve** by default - update stale or incomplete implemented behavior while preserving valid structure, prose, links, and unrelated scope.
- **Replace** only when the user explicitly requests replacement for named files or the approved scope. Replacement still may not invent behavior or affect unrelated files.
- **Leave unchanged** when the existing file already accurately covers the recovered feature.

Require explicit approval of this treatment in the manifest. New files need no overlap warning but still require manifest approval.

## Feature Manifest

Before writing, present a manifest containing:

- each proposed `docs/features/**/*.md` path;
- the feature's behavioral responsibility and boundary;
- why it belongs in the approved scope;
- principal implementation and test evidence;
- dependencies on other documented features;
- confidence and unresolved non-conflicting uncertainty; and
- whether the file is new, unchanged, reconciled, or explicitly replaced.

Use existing repository naming and feature-document conventions when they are coherent. Otherwise choose stable domain-oriented paths and a structure suited to each feature; Wayfinder prescribes no universal feature-file format. Do not create one file per source module, fixed template sections with no content, placeholder files, implementation task lists, increments, research files, or generated implementation documentation.

Feature documents should make implemented behavior navigable and durable. Include the feature's purpose, actors or consumers, behavior and rules, boundaries, important states or flows, permissions, failure behavior, constraints, and evidence links where relevant. State conditional or configuration-dependent behavior precisely. Keep implementation detail only when it is necessary to explain a stable contract or constraint.

## Write And Validate

Write only after scope and manifest approval. Preserve unrelated repository changes and feature files. For multiple files, draft the complete approved set before applying it so cross-links and terminology can be checked together.

Validate that:

- every documented behavioral claim is supported by cited or readily traceable repository evidence;
- no behavior supported only by the PRD root, a PRD detail, a roadmap, dead code, speculation, or desire is presented as implemented;
- each approved feature maps to one clear owning document and overlapping responsibilities are linked rather than duplicated;
- feature boundaries match the approved scope and repository domain language;
- existing valid content was preserved unless replacement was explicitly approved;
- all internal Markdown links resolve;
- uncertainties are explicit and do not conceal material conflicts; and
- no files outside the approved `docs/features/` manifest changed.

Fix documentation defects inline. If validation reveals a material source conflict, discard the draft, leave existing feature files unchanged, and report the conflict under the abort rules.

After success, report the approved scope, files created/reconciled/replaced/left unchanged, primary evidence used, unresolved non-conflicting uncertainties, and validation result. Ask the user to review the feature files and revise only in response to that review.
