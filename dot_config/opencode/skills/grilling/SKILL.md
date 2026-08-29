---
name: grilling
description: You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or resolving underspecified decisions - except while the manually invoked Brainstorming workflow is active. Clarifies intent, requirements, constraints, and success conditions for any caller, including Implement and Update orchestrators, before action begins. Also use it when the user says "grill me" or "let's grill this".
---

# Grilling

Interrogate creative work until the user and caller share a precise understanding of what is being decided or changed. Any direct request, agent, or skill may invoke Grilling. Grilling does not choose or invoke the next workflow; after confirmation, return control and the accepted understanding to the caller.

Never invoke or enter Grilling while `/brainstorming` is active. Brainstorming owns its complete question and confirmation flow and is the sole exception to Grilling's automatic creative-work trigger.

<HARD-GATE>
Do not perform the creative change while material intent, behavior, boundaries, or success conditions remain unresolved. Reach shared understanding and receive confirmation first. Grilling itself does not implement, create a PRD, or invoke a follow-on skill.
</HARD-GATE>

## Determine Context

Use **Wayfinder context** only when Wayfinder explicitly invoked Grilling, either while charting or while resolving an active `wayfinder:grilling` issue. The presence of `docs/product-specification.md`, a Wayfinder map, or Wayfinder labels in the repository does not by itself activate this context.

Use **Implement context** only when the active `implement` orchestrator explicitly invokes Grilling for the current implementation run. The presence of `.temp/subagents.md`, implementation signals, `docs/.generated/`, an implementation branch, or another implementation artifact does not activate this context by itself.

Programmer, Database Engineer, Test Engineer, Runtime Code Reviewer, and code-review subagents may not invoke Grilling during Implement. If one does, return `invalid-implement-caller` and do not fall back to general context.

Use **Update context** only when the active `update` orchestrator explicitly invokes Grilling for the current update run. The presence of update commits, review findings, selected documentation, or an update branch does not activate this context by itself.

Every other invocation uses **general context**, regardless of whether it came directly from the user or from another agent or skill.

## Shared Process

1. **Inspect context** — read the relevant repository files, current behavior, constraints, and prior decisions before asking questions.
2. **Bound the question** — identify what must be understood now and separate unrelated or independently large work.
3. **Build the question tree** — map unresolved decisions and their prerequisites.
4. **Ask adaptive rounds** — work only the current frontier, using one to five coherently related questions.
5. **Investigate facts** — use files, tools, primary sources, or subagents rather than asking the user for discoverable information.
6. **Compare real alternatives** — present consequences and a recommendation when a meaningful choice exists.
7. **Stress-test the understanding** — probe edge cases, failure behavior, boundaries, and success conditions.
8. **Confirm** — present the resulting shared understanding in coherent sections and get explicit confirmation.
9. **Return** — hand the confirmed understanding back to the caller without selecting what happens next.

## Adaptive Question Rounds

The **frontier** is the set of unresolved questions whose prerequisites are settled. Ask only questions that can be answered now without guessing at another open answer.

Each round contains between one and five questions:

- Ask one when only one coherent decision is ready.
- Ask two when two closely related decisions can be answered independently.
- Ask three to five when a coherent cluster genuinely benefits from being considered together.
- Never pad a round to reach three or any other target.
- Never combine unrelated questions merely because the tool permits a larger batch.
- Never put a question in the same round as another question it depends on.

Map each structured question to one entry in OpenCode's `question` tool:

- `header`: a short title of at most 30 characters.
- `question`: the complete decision with enough context to answer it.
- `options`: concise choices whose descriptions explain their consequences. Put the recommendation first and append ` (Recommended)` to its label.
- `multiple`: use only when selecting more than one choice is valid.

Use the automatically provided custom-answer option instead of adding "Other." Use natural conversation when fixed options would constrain a genuinely open answer.

Each response reshapes the tree. Recompute the frontier before asking again. If fact-finding runs in parallel, ask only unrelated frontier questions while downstream questions wait.

## Scope And Alternatives

If the request combines independent systems or decisions too large to clarify coherently, say so before drilling into details. Separate the work and grill only the currently agreed boundary.

Do not manufacture alternatives for requirements the user has already fixed. Where a real choice remains:

- present two or three materially different approaches;
- state their consequences, risks, and boundaries;
- recommend the smallest approach that satisfies the accepted need; and
- revise later questions around the answer.

Before confirmation, test the emerging understanding with concrete scenarios. Cover normal behavior, important edge cases, failure and recovery expectations, exclusions, and observable success where relevant. Do not force irrelevant categories onto a small request.

## General Context

In general context:

- inspect only context relevant to the creative request;
- clarify intent, behavior, constraints, boundaries, failure cases, and success conditions at the depth the request needs;
- do not assume a PRD, Wayfinder map, issue tracker, feature document, or increment exists;
- do not create or revise those artifacts;
- do not apply Wayfinder issue-loading or resolution rules; and
- after confirmation, return a concise record of the accepted understanding to the caller.

The caller decides whether to edit code, write documentation, invoke another skill, stop, or do something else.

## Implement Context

When the active Implement orchestrator invokes Grilling, it must provide:

- `RUN_ID` and current implementation phase;
- the exact decision or ambiguity to resolve;
- applicable `.temp/subagents.md` spans when ledger evidence defines the question;
- complete authoritative and supplementary manifests with per-path read statuses, including every PRD corpus member or approved complete-absence evidence;
- the implementation work, acceptance evidence, or phase transition blocked by the decision.

If a required input is missing, return `invalid-implement-invocation` with the missing field names. Do not fall back to general context.

Keep the question tree inside the supplied implementation decision. Read only the context needed to resolve it. Never read, search, quote, summarize, or inspect contents under `docs/features/` or `docs/increments/`. Read `docs/prd/` only through exact paths in the supplied authoritative manifest and never rediscover the corpus. Treat every present authoritative-manifest member as co-authoritative, report a material conflict rather than choosing a winner, and treat every supplementary-manifest member as equal non-authoritative context that cannot create, widen, or override requirements.

Do not reopen settled product decisions, broaden implementation scope, choose a phase transition, edit implementation or documentation, write the coordination ledger, invoke another skill, launch a subagent, or perform the resulting work. When repository evidence can answer a factual question, investigate it instead of asking the user. Grill only the unresolved intent, behavior, boundary, tradeoff, or success condition supplied by the orchestrator.

After confirmation, return a structured implementation resolution containing the accepted decision, affected authoritative paths and requirement locations, supplementary context consulted, acceptance conditions, applicable project paths or ledger request IDs, implementation constraints, verification consequences, and any genuinely unresolved blocker. The Implement orchestrator owns recording the decision, updating assignments, resuming workers, and advancing or repairing the workflow.

## Update Context

When the active Update orchestrator invokes Grilling, it must provide:

- the current Update phase and whether this is the initial or a repair pass;
- the exact decision, ambiguity, or material conflict to resolve;
- the user's authoritative invocation text and current acceptance conditions;
- every exact selected or root-expanded documentation path and its role;
- the implementation or verification work blocked by the decision; and
- relevant project paths, findings, commands, and evidence.

If a required input is missing, return `invalid-update-invocation` with the missing field names. Do not fall back to general or Implement context.

Keep the question tree inside the supplied Update decision. Read only the context needed to resolve it. Under `docs/`, read applicable `docs/agents/` instructions and only the exact `docs/product-specification.md`, `docs/prd/...`, `docs/features/...`, `docs/research/...`, or other documentation paths supplied by the orchestrator's immutable selection manifest. The orchestrator has already expanded a selected PRD root; do not enumerate documentation directories, discover adjacent files, or follow documentation links yourself. Treat the invocation text as authoritative and selected docs as supplementary; report a material conflict instead of choosing a winner.

Do not broaden scope, choose a phase transition, edit files, invoke another skill, launch a subagent, commit, or perform the resulting work. Investigate discoverable repository facts instead of asking the user. Grill only unresolved intent, behavior, boundaries, tradeoffs, conflicts, or success conditions.

After confirmation, return a structured Update resolution containing the accepted decision, affected invocation requirement, selected documentation consulted, acceptance conditions, affected project paths or finding IDs, implementation constraints, verification consequences, and any unresolved blocker. The Update orchestrator owns recording the decision and resuming the workflow.

## Wayfinder Context

When Wayfinder explicitly invokes Grilling:

1. Read [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md), validate the root and every detail member, and load the complete corpus as the co-authoritative product boundary.
2. Load the actual Wayfinder map as the low-resolution planning view.
3. Determine whether Wayfinder is charting or resolving an active issue.
4. Coordinate with `/domain-modeling` as a companion discipline. Domain terminology conflicts and edge cases join the appropriate Grilling frontier rather than starting a second interview.

### While charting

- Read existing feature, research, increment, and domain documents relevant to the PRD.
- Work breadth-first across the product to identify the remaining high-level grilling decisions, focused research questions, useful prototype questions, and dependent fog.
- Use adaptive rounds; breadth-first does not mean combining unrelated questions into one round.
- Return the confirmed decision boundaries, candidate issues, dependencies, and fog to Wayfinder.
- Do not create tracker issues, write planning documents, or resolve any candidate issue. Wayfinder owns chart creation and issue wiring.

### While resolving an issue

1. Reload the complete PRD corpus, then load the active grilling issue and directly relevant feature, research, increment, and domain documents.
2. Keep the question tree inside the active issue. Do not reopen unrelated PRD decisions or expand the destination.
3. When the issue cannot be resolved without research or a prototype, follow Wayfinder's supporting-issue rules. Resolve required support, bring its results back into this question tree, and continue the same grilling issue.
4. Leave research or prototypes that are consequences of the accepted answer for later, as Wayfinder requires.
5. Present the complete proposed resolution and receive the user's confirmation.
6. Return that confirmed resolution and its artifact implications to Wayfinder. Wayfinder owns tracker comments, closure, map updates, and planning-document writes.

Do not implement, create or revise the PRD, resolve a second grilling issue, or independently mutate the issue tracker.

## Domain Modeling Companion

When `/domain-modeling` is active, treat it as part of the same conversation:

- surface glossary conflicts immediately;
- replace vague or overloaded language with proposed canonical terms;
- add concrete domain scenarios to the relevant question frontier;
- keep unrelated domain questions out of the current round; and
- capture confirmed terminology or qualifying ADRs through Domain Modeling's own rules.

Grilling owns the interview flow. Domain Modeling sharpens the language and records confirmed domain knowledge; it does not run a parallel set of questions.

## Confirmation

The session is done when the question frontier is empty and the user confirms the resulting understanding. Present it in sections proportionate to the work; a tiny change may need only a few sentences, while a cross-cutting decision may need behavior, boundaries, failure cases, and success conditions separated for review.

Before returning, check for:

1. unresolved placeholders or assumptions;
2. contradictions between accepted answers;
3. scope that silently widened or narrowed;
4. terms used inconsistently; and
5. success conditions that cannot be observed.

Fix clear presentation defects and reopen questions when the defect reflects a real unresolved decision.

## Visual Companion

Offer the visual companion only when a question would genuinely be clearer shown than described. The offer must be its own message:

> This next part might be easier if I show you. I can put together mockups, diagrams, and comparisons in a browser tab as we go. It can be token-intensive. Want me to open it?

If the user accepts, read [the shared visual companion guide](../brainstorming/visual-companion.md) before starting it. Use the shared scripts under `../brainstorming/scripts/`.

Decide per question:

- Use the browser for mockups, spatial relationships, diagrams, and visual comparisons.
- Use the terminal for requirements, scope, terminology, tradeoffs, and conceptual choices.

Do not offer the companion if no genuinely visual question arises, and do not keep using it after the conversation returns to nonvisual questions.
