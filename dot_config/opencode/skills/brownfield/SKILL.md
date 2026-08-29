---
name: brownfield
description: Reverse-engineer an existing or cloned product, explore improvements, and create or revise a monolithic or split PRD rooted at docs/product-specification.md. Use only when explicitly invoked for a brownfield project or a project without a trustworthy PRD.
disable-model-invocation: true
---

# Brownfield Product Specification

Turn an existing product into an approved future-facing PRD rooted at `docs/product-specification.md`. Before inspecting or authoring PRD files, read and follow [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md). This is Brainstorming's sister workflow for brownfield projects: repository evidence establishes what exists, then collaborative exploration establishes what should be preserved, changed, or removed.

Do not invoke `/grilling`; this skill owns its exploration, question rounds, alternatives, confirmation, and PRD review. Do not invoke Brainstorming, Wayfinder, Reverse Features, or another follow-on workflow. End with an approved PRD and let the user choose what happens next.

<HARD-GATE>
Do not create, revise, move, or delete any PRD member until you have established the current product from evidence, explored the target product, presented the resulting definition and proposed PRD manifest, and received the user's approval. Do not implement product code during this workflow.
</HARD-GATE>

## Process

1. **Establish the repository boundary** - identify the product, relevant packages, runnable surfaces, and excluded or third-party areas.
2. **Recover the current product** - inspect implementation, tests, interfaces, documentation, configuration, and history; run safe read-only checks when they materially clarify behavior.
3. **Present the baseline** - distinguish confirmed behavior, inferred behavior, stale or conflicting documentation, defects, and unknowns.
4. **Explore the target** - establish users, problems, desired outcomes, preserved behavior, improvements, removals, constraints, non-goals, and acceptance boundaries.
5. **Work the question tree** - resolve open product decisions in dependency order using adaptive question rounds and real alternatives.
6. **Confirm the product definition** - present the complete improved target and its relationship to the baseline; obtain explicit approval.
7. **Choose the PRD layout** - keep a monolithic root unless stable product domains make it unwieldy; propose and obtain approval for the complete file manifest before changing layout or membership.
8. **Write the PRD** - create or revise the complete approved PRD tree with the approved target product.
9. **Self-review and user review** - fix corpus and document defects, ask the user to review every changed member, and revise until accepted.
10. **Stop** - report the root and changed detail paths without invoking or choosing a follow-on workflow.

## Existing PRD Gate

If `docs/product-specification.md` or any `docs/prd/**/*.md` file already exists, load and validate the complete PRD corpus during baseline recovery but do not silently revise it. Before target exploration:

1. Warn that this workflow can replace or materially revise an accepted product definition.
2. Summarize the corpus manifest and whether each member appears aligned, stale, incomplete, structurally invalid, or contradicted by repository evidence.
3. Ask whether to continue with Brownfield or stop and leave the PRD unchanged.

Proceed only after explicit approval. Treat every existing PRD member as a co-authoritative product claim to reconcile, not automatic proof of implemented behavior. Preserve accepted content that remains consistent with the approved target and make only approved changes across the corpus.

## Recover The Baseline

Read facts from the repository before asking the user to explain them. Inspect, where present and relevant:

- the complete PRD corpus, plus `AGENTS.md`, `CLAUDE.md`, and `CONTEXT.md`;
- product, feature, research, roadmap, architecture, and decision documents;
- user-facing entry points, routes, commands, public interfaces, and integrations;
- domain and application logic, persistence, permissions, configuration, and failure handling;
- tests, fixtures, schemas, generated interfaces, and dependency manifests; and
- recent history when it explains product intent or current constraints.

Use subagents for independent repository areas when the codebase is too large to inspect coherently in one pass. Prefer implementation and executable tests over prose when determining current behavior. A test proves an expectation, not necessarily a working product; distinguish tested, observed, and merely inferred behavior.

Do not mistake implementation accidents for desired requirements. Surface apparent defects, dead paths, incomplete flows, and documentation conflicts rather than silently preserving or correcting them in the target.

Before exploring improvements, present a concise baseline containing:

- product surfaces and users;
- confirmed capabilities and important constraints;
- inferred or uncertain behavior and why it is uncertain;
- material conflicts among code, tests, runtime behavior, and documentation; and
- the proposed product boundary for this PRD.

Resolve material baseline uncertainty with investigation first and user decisions second. If the repository contains multiple independent products, agree which product the PRD covers before continuing.

## Explore The Improved Target

The PRD describes the approved future product, not a historical inventory. For each material area, determine whether current behavior is:

- preserved as-is;
- improved with a stated outcome and acceptance boundary;
- deliberately removed; or
- excluded from the target.

Do not assume every existing capability belongs in the future product. Do not turn every code defect into a product requirement. Separate product behavior from implementation strategy, migration tasks, refactoring preferences, and delivery sequencing.

Map unresolved decisions as a dependency tree. Ask one to five coherently related questions from the current frontier. Use OpenCode's `question` tool for structured choices, put a recommendation first only when justified, and use natural conversation when fixed choices would distort the answer. Investigate discoverable facts instead of asking the user for them.

Where a meaningful choice exists, compare two or three materially different alternatives with consequences, risks, and boundaries. Recommend the smallest option that achieves the accepted outcome. Do not manufacture alternatives for settled requirements or trivial details.

Stress-test the emerging target against normal workflows, important edge cases, failure and recovery behavior, compatibility constraints, quality expectations, explicit non-goals, and observable acceptance conditions. Return to exploration when confirmation exposes ambiguity.

## PRD Contract

The PRD tree defined by the shared corpus contract is the sole durable output of this skill.

- Write the complete approved target product, including preserved behavior where it remains part of that target.
- Default to a monolithic root. Propose a split only when stable product-domain boundaries make one complete root unwieldy, and require approval of every path and responsibility.
- In a split layout, keep product-wide orientation, corpus navigation, and the outcome-level roadmap in the root; put domain-level product requirements in `docs/prd/**/*.md`.
- Use baseline findings to explain constraints only when they matter to product behavior; do not turn the PRD into a code inventory or audit report.
- Clearly distinguish current limitations that constrain the target from implementation details that may change.
- Record goals, behavior, boundaries, failure expectations, quality conditions, non-goals, and acceptance criteria at the depth the product needs.
- Keep research and inference distinguishable from accepted requirements.
- Use the project's domain vocabulary and link durable sources when they materially clarify a requirement.
- Treat the root and every detail as one co-authoritative specification. Do not create implementation tasks, increments, feature files, or another specification.

After writing, review the whole PRD corpus with fresh context. Validate its layout and membership against the shared contract, remove placeholders, reconcile contradictions and duplicate ownership, eliminate ambiguous requirements, verify that acceptance conditions are observable, and ensure every member consistently describes the approved future product rather than drifting between current and target states. Fix clear defects inline, then request user review and revise only in response to that review.

## Visual Companion

Offer the visual companion only when a question would genuinely be clearer shown than described. The offer must be its own message:

> This next part might be easier if I show you. I can put together mockups, diagrams, and comparisons in a browser tab as we go. It can be token-intensive. Want me to open it?

If accepted, read [the shared visual companion guide](../brainstorming/visual-companion.md) before starting it. Use the shared scripts under [`../brainstorming/scripts/`](../brainstorming/scripts/). Use visuals for interfaces, spatial relationships, flows, and comparisons; use text for requirements, scope, terminology, and tradeoffs. Decide separately for each question and stop using the companion when it no longer improves clarity.
