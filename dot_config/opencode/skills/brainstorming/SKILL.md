---
name: brainstorming
description: Manually explore and refine a product idea into a monolithic or split PRD rooted at docs/product-specification.md. Use only when explicitly invoked to create or substantially revise the PRD; never invoke automatically for ordinary creative work.
disable-model-invocation: true
---

# Brainstorm A Product Specification

Turn a product idea into an approved PRD rooted at `docs/product-specification.md` through careful collaborative exploration. Before inspecting or authoring PRD files, read and follow [the shared PRD corpus contract](./PRD-CORPUS.md). This skill owns product definition before Wayfinder: it discovers what product should exist, makes meaningful alternatives explicit, and records the complete accepted target in the PRD.

Do not invoke `/grilling` at any point. Brainstorming owns its own exploration, question rounds, alternatives, confirmation, and PRD review; Grilling must not wrap or interrupt this workflow. Do not invoke Wayfinder or another follow-on workflow. End with an approved PRD and let the user choose what happens next.

<HARD-GATE>
Do not create, revise, move, or delete any PRD member until you have explored the product, presented the resulting product definition and proposed PRD manifest, and received the user's approval. Do not implement product code during this workflow.
</HARD-GATE>

## Process

1. **Explore context** — inspect the repository, existing product documentation, current behavior, and relevant history before asking questions.
2. **Bound the product** — establish the intended user, problem, outcomes, constraints, acceptance boundary, and explicit non-goals.
3. **Work the question tree** — resolve open product decisions in dependency order using adaptive question rounds.
4. **Compare real alternatives** — present two or three approaches with consequences and a recommendation only where a meaningful choice exists.
5. **Confirm the product definition** — present coherent sections sized to their complexity and get approval as understanding develops.
6. **Choose the PRD layout** — keep a monolithic root unless stable product domains make it unwieldy; propose and obtain approval for the complete file manifest before changing layout or membership.
7. **Write the PRD** — create or revise the complete approved PRD tree, preserving accepted existing content outside the approved change.
8. **Self-review** — check the complete PRD corpus for structural errors, placeholders, contradictions, scope drift, ambiguous requirements, duplicate ownership, and incomplete acceptance conditions; fix problems inline.
9. **Request document review** — ask the user to review every changed PRD member and revise it until accepted.
10. **Stop** — report the root and changed detail paths. Do not invoke Wayfinder or choose the next workflow for the user.

## Explore First

Read the repository before asking the user to explain facts already available locally. At minimum, inspect:

- the complete PRD corpus if `docs/product-specification.md` or any `docs/prd/**/*.md` file exists;
- `AGENTS.md`, `CLAUDE.md`, and `CONTEXT.md` when present;
- existing product, feature, research, or roadmap documents relevant to the idea;
- the current application structure and behavior when revising an existing product; and
- recent decisions or history when they materially constrain the product.

If the requested product contains multiple independent products or cannot be defined coherently in one PRD corpus, surface that immediately. Agree on the product boundary before exploring details. Do not silently define only one part while implying the whole request was covered.

## Adaptive Question Rounds

Map unresolved product decisions as a dependency tree. The **frontier** is the coherent set of questions whose prerequisites are settled and can be answered now without guessing.

Ask between one and five questions in a round:

- Ask one when only one coherent decision is ready.
- Ask two when two closely related decisions can be answered independently.
- Ask three to five when a coherent cluster genuinely benefits from being considered together.
- Never pad a round to reach a preferred count.
- Never combine unrelated questions merely because they are simultaneously answerable.
- Never ask a question whose answer depends on another question in the same round.

Use OpenCode's `question` tool for structured choices. Each question must have a short header, complete context, concise options with consequences, and the recommended option first when there is a recommendation. Use the automatic custom-answer option rather than adding an "Other" choice. Use natural conversation when fixed choices would distort an open-ended answer.

Each response reshapes the tree. Recompute the frontier before the next round. Investigate facts available from files, tools, primary sources, or subagents instead of asking the user to retrieve them. Decisions remain the user's.

## Alternatives And Confirmation

Do not manufacture alternatives for settled requirements or trivial details. When a real choice exists:

- present two or three materially different approaches;
- explain the consequences, boundaries, and risks of each;
- recommend the smallest approach that satisfies the accepted product outcome; and
- let the user's response reshape later questions.

Once the important branches are settled, present the product definition in coherent sections. Scale each section to its complexity and confirm it before relying on it. Cover the user and problem, product outcomes, behavior, boundaries, failure expectations, quality conditions, and acceptance criteria where relevant. Return to exploration whenever confirmation exposes ambiguity.

## PRD Contract

The PRD tree defined by `PRD-CORPUS.md` is the sole durable output of this skill.

- If no PRD exists, write a complete monolithic or approved split specification from the accepted understanding.
- If a PRD exists, load and validate the complete corpus, make only the approved revision, and preserve unrelated accepted content across all members.
- Default to the monolithic layout. Propose a split only when stable product-domain boundaries make one complete root unwieldy, and require approval of every path and responsibility.
- In a split layout, keep only product-wide orientation, corpus navigation, and the outcome-level roadmap in the root. Put domain-level product requirements in `docs/prd/**/*.md`.
- Record product behavior and acceptance boundaries, not implementation task lists or delivery increments.
- Keep research distinguishable from accepted requirements.
- Use the project's domain vocabulary and link relevant feature or research sources when they already exist.
- Treat the root and every detail as one co-authoritative specification; do not create another specification elsewhere.

After writing, review the whole PRD corpus with fresh context:

1. Remove placeholders and vague promises.
2. Reconcile contradictions between sections.
3. Ensure goals, behavior, non-goals, and acceptance criteria describe the same product boundary.
4. Resolve wording that supports materially different interpretations.
5. Ensure reduced delivery stages have not redefined the complete target product.
6. Validate every split-layout member, root link, domain ownership boundary, and cross-member requirement against `PRD-CORPUS.md`.

Fix clear defects inline, then ask the user to review the root and every changed detail member. Continue revising only in response to that review.

## Visual Companion

Offer the visual companion only when a question would genuinely be clearer shown than described. The offer must be its own message:

> This next part might be easier if I show you. I can put together mockups, diagrams, and comparisons in a browser tab as we go. It can be token-intensive. Want me to open it?

If the user accepts, read [visual-companion.md](./visual-companion.md) before starting it. Decide separately for every question whether visual or text treatment is clearer:

- Use the browser for mockups, spatial relationships, diagrams, and visual comparisons.
- Use the terminal for requirements, scope, terminology, tradeoffs, and conceptual choices.

Accepting the companion does not move every later question into the browser. Do not offer it if no genuinely visual question arises.
