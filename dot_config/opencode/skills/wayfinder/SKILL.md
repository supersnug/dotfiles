---
name: wayfinder
description: Plan delivery of a large product from the complete PRD rooted at docs/product-specification.md through grilling, research, and prototype issues, feature plans, and strictly formatted increments.
disable-model-invocation: true
---

Wayfinder plans a product too large for one agent session. It does not begin with a completely uncharted idea: the complete PRD rooted at `docs/product-specification.md` is the authoritative product target and acceptance boundary. Before reading it, load and follow [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md). Wayfinding turns that PRD into a shared map of high-level grilling decisions, supporting research and prototypes, planned features, and an ordered path of usable increments from core functionality to full releases.

The complete PRD corpus fixes the destination. Do not use Wayfinder to invent a replacement destination, reduce the accepted target, or treat an intermediate release as a new product definition. If the root is missing or the corpus is structurally invalid, stop and report the exact missing, orphaned, broken, or conflicting members rather than charting from a loose or partial idea.

## Plan, don't do

Wayfinder is **planning** by default: it resolves decisions and produces planning artifacts until the route from the PRD to full delivery is clear. The pull to implement is usually the signal that planning has reached its handoff boundary. Do not turn the map, feature documents, research documents, or increments into implementation task lists, estimates, or code changes.

## Refer by name

Every map and decision issue has a **name** — its title. In everything the human reads, refer to it by that name, never by a bare id, number, or slug. The id and URL don't vanish — a name wraps its link — but they ride _inside_ the name, never stand in for it. Refer to planning documents by their descriptive title and linked path.

## Brainstorming

Wayfinder itself must not invoke the /brainstorming skill. /brainstorming is a manually invoked workflow that creates or substantially revises the PRD corpus before Wayfinder begins; it is not a step executed by Wayfinder. Within Wayfinder, always use /grilling and /domain-modeling to explore the existing PRD, chart remaining decisions, resolve planning issues, and make informed decisions.

## The Map

The map is a single issue on this repo's issue tracker, labelled `wayfinder:map` — the canonical index for the planning effort. It is anchored to the PRD root at `docs/product-specification.md`, which indexes any split-layout details. Its child issues are high-level grilling decisions and the research or prototype questions that support them.

The map is an **index**, not a store. Detailed product behavior remains in the PRD and feature documents, research findings remain in research documents, and release boundaries remain in increment documents. The map points to those artifacts and gists resolved decisions without duplicating their detail.

**Where the map, its child issues, blocking, and frontier queries physically live is tracker-specific.** The issue tracker should have been provided to you — run `/setup-project` if not. Consult the tracker doc's "Wayfinding operations" section for how _this_ repo expresses them. If no tracker has been provided, default to the local-markdown tracker.

### The map body

The whole map at low resolution, loaded once per session. Open decisions are **not** listed — they are open child issues, found by query.

```markdown
## Destination

Deliver the complete accepted product defined by [the PRD](docs/product-specification.md) through coherent increments from core functionality to full release.

## Notes

<domain; skills every session should consult; standing preferences for this effort>

## Decisions so far

<!-- one line per closed high-level grilling issue: enough to judge relevance, then zoom the link for the detail -->

- [<closed issue title>](link) — <one-line gist of the answer and links to affected planning artifacts>

## Not yet specified

<!-- in-scope areas that depend on unresolved high-level decisions and cannot yet be planned precisely -->

## Out of scope

<!-- work ruled outside the PRD or this planning effort -->
```

### Issues

Each issue is a child of the map, sized to one 100K token agent session, and labelled `wayfinder:<type>`: `grilling`, `research`, or `prototype`.

```markdown
## Question

<the decision or investigation this issue resolves>
```

Use the issue types deliberately:

- **Grilling** (HITL): A high-level product, feature-boundary, or increment-sequencing decision that genuinely requires a live `/grilling` and `/domain-modeling` session with the human.
- **Research** (AFK): A focused investigation against primary sources whose facts are needed by a planning decision. Resolve it through `/research` using the one-main/many-parallel execution policy and separate-branch workflow below.
- **Prototype** (HITL): A cheap, rough artifact used to make an unresolved behavior or shape concrete enough for the human to evaluate. Resolve it through the `/prototype` skill and link the resulting artifact.

Do not create issues for planned features, implementation tasks, individual increments, document edits, or routine follow-up work. There is no `wayfinder:task` type; feature and increment planning lives in documents.

A session **claims** an issue by assigning it to the dev driving the map, **first**, before any work, so concurrent sessions skip it. That assignee _is_ the claim: an open, unassigned issue is unclaimed.

Blocking uses the tracker's **native** dependency relationship. An issue is **unblocked** when every issue blocking it is closed; the **frontier** is the open, unblocked, unclaimed children — the edge of the known.

The answer isn't part of the body — it is recorded on resolution. Planning artifacts created or changed by the issue are linked from its resolution comment and from the map's Decisions-so-far entry.

### Loaded issues

Never load two grilling issues at the same time. A session may load:

- one grilling issue by itself;
- one grilling issue plus any number of research or prototype issues needed to resolve it; or
- one or more research or prototype issues without a grilling issue.

Research and prototype issues may be created and loaded in the middle of a grilling issue when the live grilling exposes a factual uncertainty or a need for something concrete to react to. Resolve those supporting issues, bring their results back into the same grilling issue, and then resume and finish that grilling issue. This is an intentional interruption of one grilling session, not a second grilling session.

Only do that when the supporting work is required to answer the currently loaded grilling issue. If resolving the grilling issue merely reveals research or prototypes that should happen afterward, create and wire those follow-up issues but do not load or resolve them during that grilling session.

## Planning Artifacts

### Planned features

Write each planned feature under `docs/features/`. Feature documents have no Wayfinder-specific format: use whatever structure communicates that feature clearly and respect any existing repository convention. A feature document must remain consistent with every applicable PRD member; it refines a delivery-oriented slice of the product domains but cannot redefine them. Do not create a GitHub issue merely to represent a feature.

### Research

Research may have a `wayfinder:research` issue when it is a focused investigation supporting the map. Run it through `/research` when an unresolved planning decision needs facts from primary sources.

Before execution, identify ready research issues and their dependencies:

- Resolve one ready research issue directly in the main session.
- Resolve two or more independent ready research issues concurrently through dedicated Research subagents. Each worker must invoke `/research` for its one assigned issue and may not delegate again.
- Run dependent research in later rounds after its prerequisites return.
- Never claim the main session continues while workers run; OpenCode waits for the parallel batch.

Every research issue must:

- work on a branch different from the branch where Wayfinder is running, preferably in a separate worktree so it does not disturb the active checkout;
- use a descriptive `research/<name>` branch;
- write its findings under `docs/research/` with no Wayfinder-specific format;
- commit the research document on that research branch; and
- return the branch name, commit hash, document path, and a concise findings summary to the driving session.

Do not write or commit research directly on the active Wayfinder branch. Resolve the research issue with a summary and links to the research branch, commit, and document. Any grilling or prototype issue that needed the research links to that resolution as context. Parallel workers must use unique branches, worktrees, and artifact paths.

### Prototypes

Use a `wayfinder:prototype` issue when a planning question cannot be resolved confidently through abstract discussion alone. Invoke `/prototype` in Wayfinder context to create the smallest concrete artifact under a unique `.temp/prototypes/<issue-slug>/` directory. If this is a Git repository and `.temp/` is not ignored, add exactly `.temp/` to `.gitignore` without changing unrelated rules. The prototype must not modify production source or tracker state.

The human's verdict is the durable result. Preserve only that verdict when the artifact supplied disposable learning. Update the relevant feature document when the verdict establishes reusable product behavior, an interaction contract, a state model, or detail needed by later issues or implementation. If the need for a durable document is unclear, ask the user. Wayfinder records the verdict and any document link, then deletes only the exact owned prototype directory; never delete `.temp/`, `.temp/prototypes/`, or another workflow's files.

### Increments

Write every increment plan under `docs/increments/`. Increments cover the ordered delivery path from core functionality through the complete release; each one must produce a coherent usable outcome without redefining the PRD target.

Before creating or editing any increment, load `./INCREMENT-UNIVERSAL-FORMAT.md`, relative to this skill. It is Wayfinder's sole format authority and must be followed **strictly**. Do not modify that format file. In particular, preserve its exact required H1/H2 structure and order, obey every section contract and rule, link feature sources directly, and add no custom H1/H2 sections or extensions.

## Fog of war

The map is deliberately incomplete: don't create issues that cannot yet be stated precisely. Beyond the live issues lies the **fog of war** — in-scope planning that depends on answers still open. Resolving an issue clears the fog ahead of it, exposing new grilling, research, or prototype questions or making feature and increment documents precise enough to write.

The map's **Not yet specified** section records that dim view. It excludes behavior already fixed by the PRD, resolved decisions, live issues, completed planning documents, and anything out of scope.

**Fog or issue?** The test is whether a precise question can be worked now as a high-level grilling decision, focused research investigation, or concrete prototype.

- **Create a grilling issue when** the question is sharp, consequential across a feature or increment boundary, and requires a live human decision.
- **Create a research issue when** a focused factual investigation against primary sources will unblock planning.
- **Create a prototype issue when** a rough artifact and human reaction will unblock planning.
- **Keep it in Not yet specified when** dependencies prevent a precise question.
- **Write a planning document directly when** no issue-sized decision, investigation, or prototype is required.

## Out of scope

The PRD fixes product scope. Work beyond it is **out of scope** — it isn't fog, and it doesn't belong in **Not yet specified**. It gets one line in the map's **Out of scope** section with the reason. Out-of-scope work returns only if the PRD is deliberately revised outside this workflow.

When an existing issue turns out to sit beyond the PRD or planning destination, close it and link it from **Out of scope** with the reason. Keep it out of **Decisions so far**, which records the route actually walked.

## Invocation

Two modes. Either way, **never load or resolve more than one grilling issue per session**. Research and prototype issues may be loaded together, including as supporting interruptions required to finish the one active grilling issue. One ready research issue runs in the main session; multiple independent ready research issues run concurrently in dedicated Research workers.

### Chart the map

User invokes against the product defined by the complete PRD corpus.

1. **Load the destination.** Validate and read the root plus every discovered detail member and treat them as one co-authoritative PRD. Build a path-and-requirement coverage view so no domain member is hidden behind the root summary. Inspect existing `docs/features/`, `docs/research/`, `docs/increments/`, and relevant open and closed Wayfinder issues before proposing new work. Ignore superseded maps or submaps unless the user explicitly names them.
2. **Map the remaining decisions.** Run `/grilling` and `/domain-modeling` breadth-first across feature boundaries, required research, useful prototypes, and delivery sequencing. Distinguish high-level human decisions, focused investigations, and prototype questions from artifacts that can simply be written.
3. **Create or update the map** (label `wayfinder:map`): link the PRD root and directly relevant detail members, preserve accepted decisions, index existing planning artifacts, and sketch genuinely dependent areas into **Not yet specified**.
4. **Create the issues that are precise now** as children of the map: high-level human decisions labelled `wayfinder:grilling`, focused investigations labelled `wayfinder:research`, and concrete reaction questions labelled `wayfinder:prototype`. Then wire blocking edges in a second pass. Do not create issue-per-feature or issue-per-increment plans, generic task issues, or issues for routine document edits.
5. **Resolve ready research.** Claim every research issue before work begins. If exactly one unblocked research issue is ready, run `/research` directly. If multiple independent research issues are ready, launch one dedicated Research worker per issue concurrently; every worker invokes `/research`. Give each issue a separate `research/<name>` branch, worktree, and `docs/research/` artifact, and require a commit. Process dependent research in later rounds.
6. **Record research resolutions.** For each completed research issue, post the direct answer, limitations, branch, commit, and document link as a resolution comment; close the issue; and append its linked gist to the map's Decisions-so-far. Wire any newly exposed dependencies or issues without resolving HITL work.
7. Stop — charting is one session's work; it resolves no HITL issue.

If the PRD, existing feature plans, and increments already make the whole delivery route clear, do not manufacture issues. Update the map index if needed and stop.

### Work through the map

User invokes with a map (URL or number). Issues are **optional** — without any named issues, choose from the frontier under the loading rules above.

1. Load the **map** — the low-resolution view of the planning effort, not every issue body.
2. Reload and validate the complete PRD corpus, then load the directly relevant feature, research, and increment documents as supporting context. Surface material PRD corpus changes since charting before resolving issues.
3. Choose the loaded issue set. If the user named issues, use them if they satisfy the loading rules. Otherwise take the first frontier grilling issue, or one or more frontier research/prototype issues when no grilling issue is being worked. **Claim each issue** before doing work on it; claim a supporting issue created mid-session before resolving it.
4. Resolve each issue according to type: use `/grilling` and `/domain-modeling` for the single grilling issue, `/research` for research issues, and `/prototype` in Wayfinder context with live human reaction for prototype issues. Run one ready research issue in the main session or multiple independent ready research issues concurrently in dedicated Research workers. Research informs HITL work but never substitutes for the human's answer.
5. While grilling, create and load one or more supporting research/prototype issues if the grilling cannot be completed without their results. Run one required research issue directly or fan multiple independent required research issues out to dedicated Research workers. Build required prototypes under unique `.temp/prototypes/` directories and obtain the human's verdict. Return all required findings and verdicts to the same conversation, then continue grilling until the original issue is resolved. Do not resolve research/prototype issues that are merely follow-ups produced by the grilling decision.
6. Update the affected planning artifacts. Put planned feature behavior under `docs/features/`; write a prototype-derived feature update only when its verdict establishes durable behavior or contracts, asking the user when uncertain. Put increment plans under `docs/increments/` and strictly validate them against `./INCREMENT-UNIVERSAL-FORMAT.md`. Research remains committed under `docs/research/` on its own branch until deliberately integrated.
7. Record each resolution: post the answer, research links, prototype verdicts, and planning-artifact links as a **resolution comment**; **close** the issue; and append a linked one-line context pointer to the map's Decisions-so-far. Close required supporting issues before closing the grilling issue they unblock.
8. Clean up resolved prototypes only after their verdict and any required feature document are safely recorded. Delete exactly each owned `.temp/prototypes/<slug>/` path. Preserve interrupted or unresolved prototypes and report their paths as pending cleanup.
9. Add newly surfaced grilling, research, or prototype issues (create-then-wire). Leave post-decision research and prototype follow-ups open for a later session. Graduate cleared fog into those issues or directly into the appropriate planning documents. If the answer invalidates another issue or planning artifact, update it without erasing unrelated accepted work.

The user may run unblocked issues in parallel, so expect other sessions to be editing the tracker and repository concurrently.
