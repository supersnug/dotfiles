---
name: code-review
description: Review changes since a fixed point along Standards and Spec axes, including dedicated Implement and Update modes. Runs both reviews in parallel subagents and reports them side by side. Use for branches, PRs, work-in-progress changes, "review since X", Implement Phase 7, or an Update review invocation.
---

Two-axis review of the diff between `HEAD` and a fixed point the user supplies:

- **Standards** — does the code conform to this repo's documented coding standards?
- **Spec** — does the code faithfully implement the originating issue / spec?

Both axes run as dedicated **parallel one-shot subagents** so they do not pollute each other's context, then the orchestrator aggregates their findings. Use `standards-code-reviewer` for the Standards axis and `spec-code-reviewer` for the Spec axis. Review subagents do not edit code, invoke skills, or communicate through `.temp/subagents.md`. They may delegate one bounded evidence-gathering task to `research` or `explore` under the restrictions in their agent prompts; they remain responsible for the complete axis review.

Use concurrent foreground `subagent` calls when review results are the next required work. If independent orchestrator work remains, use `background: true`, retain each returned `sessionID`, and consume completion notifications without polling. A launch acknowledgement is not a completed review. Keep the reviewed diff stable and collect both completed axis results before aggregation or repair.

## Invocation Modes

### Implement Phase 7

This subsection is the complete execution procedure for Implement invocations. It takes precedence over all later binary Implement/standalone branches. Standalone and Update behavior is unchanged.

Require the Implement run ID, immutable `BASE_SHA`, candidate `IMPLEMENTATION_SHA`, mode (baseline or repair recheck), exact complete authoritative and supplementary manifests with read statuses, standards sources, forbidden contents, and self-contained applicable restriction approvals with provenance (or `none`). For a recheck also require the prior covered endpoint, stable finding and coverage records, and exact repair delta. Validate the endpoints and approved scope; reject incomplete invocation without falling back to another mode. Never open `docs/features/` or `docs/increments/`, even through Git, discover a replacement issue/spec, or ask a reviewer to read the ledger. Supplementary materials cannot create requirements.

1. **Plan coverage before dispatch.** For a baseline, partition the complete two-axis review into named, non-overlapping primary units by changed subsystem or authoritative feature/requirement group. Include an explicit shared-path/cross-feature unit where required. The union of Standards units must cover the complete changed scope; the Spec units must cover every authoritative member and generated feature requirement, including applicable unchanged code that could leave a requirement unmet. Resolve cross-document conflicts without choosing a winner; unresolved authority is inconclusive. For a recheck, map each old finding and the old-to-new delta to directly changed and dependent units; check the validity of every unit not rerun. Invalidate on changed authorities, uncertain dependencies, renames, or changes to shared behavior as applicable. A gap never counts as coverage.
2. **Keep each prompt and review bounded.** Use the dedicated Standards or Spec reviewer for the assigned unit, at pinned endpoints. Explicitly restrict each reviewer to that unit for its prompt and relay the required role-authority fields and approvals. Give exact paths and ranges, only the authority needed for the unit, necessary cross-cutting rules, and the relevant prior findings with evidence on recheck. Do not paste the entire diff, all authority text, or previous transcripts into each prompt. For standards units provide the documented rules, relevant smell baseline below, and severity scale; for spec units provide exact requirement sources and the severity scale. The parent accounts for the complete manifests and tracks coverage; not every individual reviewer sees the entire project. Slice or page the diff by path. Split units early if estimated input plus tool-output workload threatens half the verified model context; if the limit or usage is unknown, use smaller units (target below 64K estimated tokens, not the maximum). Do not assume a model size or that compaction starts at a particular percentage.
3. **Keep completed evidence outside the reviewer’s context.** Return each unit with ID, axis, covered exact paths/requirements, evidence dependencies, pinned endpoint, confirmed findings in critical-to-low order with stable IDs and exact authority/evidence, optional suggestions separately, and any missing coverage. Keep responses within the reviewer’s bounded output; split oversized units rather than drop evidence. The Implement orchestrator records each completed unit promptly. If compaction or interruption loses a unit, preserve completed units; retry only the missing unit once with smaller scopes and fresh, self-contained assignments. If still incomplete, return inconclusive coverage and stop. Do not change the reviewed diff while review is in flight.
4. **Aggregate rather than restart.** Return Standards and Spec separately with covered/invalidated/uncovered units, precise retained evidence, open confirmed defects vs optional observations, and the exact covered endpoint and range. On recheck verify closure against the original findings and look for regressions caused by repairs or invalidated coverage. Do not silently suppress a concrete defect; call out whether it is in the recheck boundary or needs the user’s decision. Never present a sampled, stale or partial review as passed.

### Update Mode

Use Update mode only when the active `update` orchestrator explicitly invokes this skill. It must provide:

- fixed point `BASE_SHA` and current committed endpoint `HEAD`;
- the user's authoritative invocation text and observable acceptance conditions;
- every exact selected or root-expanded `docs/product-specification.md`, `docs/prd/...`, `docs/features/...`, `docs/research/...`, or other documentation path, content, and supplementary role;
- the Update documentation boundary; and
- repository standards sources, limited under `docs/` to applicable `docs/agents/` files.

If any required input is missing, return `invalid-update-invocation` with the missing fields. Do not fall back to standalone or Implement mode.

In Update mode, validate both endpoints and review the complete `BASE_SHA..HEAD` range. Do not discover an issue or specification, inspect unselected documentation, enumerate documentation directories, follow documentation links, or use `.temp/subagents.md`. The Update orchestrator has already expanded a selected PRD root into exact supplied paths. Treat the invocation text as the primary specification and selected docs as supplementary context that cannot silently override it. Report a material conflict rather than choosing a winner.

These Update rules override every later binary implement/standalone branch:

1. Pin the supplied range with `git diff <BASE_SHA>..<HEAD>` and `git log <BASE_SHA>..<HEAD> --oneline`.
2. Use only the supplied invocation, acceptance conditions, and selected docs as the Spec-axis sources.
3. Use only the supplied standards sources plus the unchanged smell baseline below.
4. Launch the unchanged `standards-code-reviewer` and `spec-code-reviewer` concurrently. Give both the exact range and documentation boundary. Give Standards the supplied standards, complete smell baseline, and severity scale. Give Spec the invocation text, acceptance conditions, selected docs with their supplementary role, and severity scale; require every finding to quote the invocation or an accepted requirement source.
5. Aggregate under separate `## Standards` and `## Spec` headings, preserve all stable IDs and severities, and report the reviewed range and selected-source statuses. Missing context or an incomplete axis is inconclusive, not passed.

### Standalone Review

For ordinary branch, PR, or work-in-progress review, use the discovery steps below. The issue tracker should normally be configured in `docs/agents/issue-tracker.md`; if it is not and issue discovery is required, report that limitation rather than mutating project setup during review.

## Process

### 1. Pin the fixed point

Use the fixed point supplied by the caller. In implement mode this is `BASE_SHA`; in standalone mode it may be a commit SHA, branch, tag, `main`, `HEAD~5`, or another resolvable ref. If standalone mode has no fixed point, ask for it.

In implement mode capture `git diff <BASE_SHA>..<IMPLEMENTATION_SHA>` and `git log <BASE_SHA>..<IMPLEMENTATION_SHA> --oneline`. In standalone mode capture `git diff <fixed-point>...HEAD` and `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm both endpoints resolve and the diff is non-empty. A bad ref, endpoint mismatch, or empty diff fails here, not inside parallel subagents.

### 2. Identify the spec source

In implement mode, read every present authoritative-manifest member and report a material conflict rather than choosing a winner. Then read every supplementary-manifest member as equal non-authoritative context that cannot create, widen, or override requirements. Do not open `docs/features/` or `docs/increments/` contents, including through Git or shell commands.

In standalone mode, look for the originating spec in this order. Before expanding a PRD root, read and apply [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md):

1. A path the user passed as an argument. If it is `docs/product-specification.md`, validate and read the complete PRD corpus under the shared contract; if it is one exact `docs/prd/...` detail, use only that detail unless the user also selected the root.
2. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.) — fetch via the workflow in `docs/agents/issue-tracker.md`.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

### 3. Identify the standards sources

Use the standards sources supplied by implement Phase 7 or, in standalone mode, discover repository documents such as `AGENTS.md`, `CODING_STANDARDS.md`, or `CONTRIBUTING.md`.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below — a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation — and, like any standard here, skip anything tooling already enforces.

Each smell reads _what it is_ → _how to fix_; match it against the diff:

- **Mysterious Name** — a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code** — the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy** — a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps** — the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession** — a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches** — the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery** — one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change** — one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality** — abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains** — long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man** — a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest** — a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### Severity scale

Use this scale independently within both review axes:

- **critical** — enables catastrophic security compromise or destructive data loss, or makes the application unable to build, start, migrate, or complete its essential workflow;
- **high** — leaves a required behavior substantially missing or wrong, creates a serious correctness or authorization failure, or violates a documented hard standard with a likely major defect;
- **medium** — causes a contained behavioral, reliability, scope, or documented-standards problem that should be corrected before completion but does not make the application broadly unusable;
- **low** — a concrete non-blocking standards, maintainability, smell, polish, or narrow spec-alignment finding that still warrants correction.

Severity describes impact, not confidence. Omit speculative findings rather than lowering their severity.

### 4. Spawn both dedicated subagents in parallel

Launch `standards-code-reviewer` and `spec-code-reviewer` concurrently. Do not substitute a generic subagent when the dedicated agent is available. The dedicated agents use OpenCode's default model; do not provide a model override when invoking them.

**`standards-code-reviewer` prompt** — include:

- The full diff command and commit list.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** pasted in full — the sub-agent has no other access to it.
- The complete severity scale above.
- The brief: "Report — per file/hunk where relevant — (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Give every finding a stable `STD-###` ID and one explicit severity: `critical`, `high`, `medium`, or `low`. Order findings within this axis from critical to low. Distinguish hard violations from judgement calls — documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Under 400 words."
- In implement mode, the exact `BASE_SHA`, implementation endpoint, forbidden-source boundary, and instruction to review the complete committed range without reading `docs/features/` or `docs/increments/` contents.
- In implement mode, every self-contained unexpired restriction approval applicable to Standards review, or explicit `none`, identified as authority relayed from the Implement orchestrator.

**`spec-code-reviewer` prompt** — include:

- The diff command and commit list.
- In standalone mode, the complete path manifest and contents of the discovered specification, including every validated PRD corpus member when the root was selected or discovered. In implement mode, the complete authoritative manifest and contents plus the separate supplementary manifest and contents.
- The complete severity scale above.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Give every finding a stable `SPEC-###` ID and one explicit severity: `critical`, `high`, `medium`, or `low`. Order findings within this axis from critical to low. Quote the spec line for each finding. Under 400 words."
- In implement mode, both complete manifests with read statuses, the forbidden-source boundary, and instruction to account for every authoritative requirement and every generated feature directory rather than sampling selected files. Require each finding to quote an authoritative member; supplementary context cannot be the sole specification source.
- In implement mode, every self-contained unexpired restriction approval applicable to Spec review, or explicit `none`, identified as authority relayed from the Implement orchestrator.

If a standalone spec is missing, skip the Spec subagent and note this in the final report. Implement mode may proceed without a PRD only when the authoritative manifest contains the recorded user-approved continuation; it never proceeds without the complete generated tree.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings — the two axes are deliberately separate (see _Why two axes_).

Require every finding in both modes to have its axis-specific stable ID and explicit severity. Preserve each subagent's critical-to-low ordering inside its own axis. If a finding lacks either field, the axis result is incomplete and must be corrected before aggregation.

In implement mode, also state the reviewed `BASE_SHA`, implementation endpoint, complete authoritative and supplementary manifest counts and statuses, generated feature-directory count, generated file count, PRD root status, detail-member count and per-path statuses. Do not claim the implementation passed an axis when its subagent failed to read required context or returned an incomplete sampled review.

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes — that's the reranking the separation exists to prevent.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
