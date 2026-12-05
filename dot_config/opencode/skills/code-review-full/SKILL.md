---
name: code-review-full
description: Manually review an entire project or explicit paths along Standards and Spec axes without requiring Git history or a comparison reference. Use for non-Git projects, full-project audits, or reviews where no diff is appropriate.
disable-model-invocation: true
---

Full-scope, two-axis review of a project or user-selected paths:

- **Standards** — does the selected project code conform to the project's documented coding standards?
- **Spec** — does the selected project faithfully implement its project-level specifications?

Use dedicated, read-only reviewers for both axes in parallel, with bounded assignments when needed. The orchestrator owns complete coverage and aggregates the two reports separately. Use `standards-code-reviewer` for the Standards axis and `spec-code-reviewer` for the Spec axis. Review subagents remain read-only: they do not edit code, invoke skills, or communicate through `.temp/subagents.md`. They may delegate one bounded evidence-gathering task to `research` or `explore` under the restrictions in their agent prompts; they remain responsible for the complete axis review.

This is a manually invoked workflow. Do not invoke it on behalf of a user or from another agent or skill. If the caller is not the user, return `invalid-agent-caller` without beginning a review.

Use concurrent foreground `subagent` calls when review results are the next required work. If independent orchestrator work remains, use `background: true`, retain each returned `sessionID`, and consume completion notifications without polling. A launch acknowledgement is not a completed review. Keep the reviewed scope stable and collect both completed axis results, or explicitly account for incomplete coverage, before final reporting. This skill reports findings; it does not launch fixes or call another skill to fix them.

## Process

### 1. Establish the review scope

If the user supplied one or more file or directory paths, use exactly those paths as review targets. Recursively enumerate regular files under supplied directories. Do not add other review targets or silently apply conventional directory exclusions to explicitly supplied paths. Record binary, unreadable, missing, and otherwise unreviewable targets separately rather than pretending they were reviewed.

If the user supplied no paths, ask this exact decision before inspecting project contents:

> No review paths were provided. Auto-discover the project review scope, type custom paths or abort?

Offer exactly these choices, relying on OpenCode's automatic custom-answer field for users who want to enter paths:

- **Auto-discover (Recommended)** — discover reviewable project files with the exclusions below.
- **Abort** — stop without reviewing.

If the user enters paths in the custom-answer field, treat them as user-supplied paths and use only those review targets.

For auto-discovery, start at the active project root without requiring Git. Enumerate regular project files while excluding:

- VCS internals such as `.git/`, `.hg/`, and `.svn/`;
- installed dependencies and vendored third-party trees such as `node_modules/` and conventional dependency vendor directories;
- caches and temporary files;
- compiler, bundler, test, and coverage output such as `dist/`, `build/`, `out/`, `target/`, and `coverage/`; and
- files or directories documented as generated artifacts, plus files carrying an unambiguous generated-file marker.

Do not infer that ordinary source, configuration, migrations, tests, documentation, lockfiles, or checked-in assets are generated merely from their extension. Build an exact review manifest and exclusion manifest. Before continuing, confirm the selected scope exists, contains at least one reviewable file, and has no unresolved path ambiguity.

The review does not require a Git repository and must not substitute tracked-file lists, commit ranges, or diffs for the complete selected scope.

### 2. Identify the spec sources

Look for project-level specification authorities in this order:

1. Specification paths the user supplied as context.
2. Project authorities such as the complete PRD corpus rooted at `docs/product-specification.md`, regular files under `docs/.generated/`, or an equivalently explicit project specification.
3. Relevant specification files under `docs/`, `specs/`, or `.scratch/` whose scope clearly covers the selected project or paths.

Authority documents may be read as review context without becoming review targets; never widen the review-target manifest beyond step 1. When the PRD root is supplied or discovered, read and apply [the shared PRD corpus contract](../brainstorming/PRD-CORPUS.md), validate the complete root-indexed corpus, and read every member as one co-authoritative project specification. An exact detail supplied without the root remains exact. Read all applicable specification authorities rather than choosing a convenient sample. If authorities materially conflict, report the conflict instead of silently choosing a winner.

If no project-level spec is discoverable, ask the user where it is. If they confirm there is no spec, skip the **Spec** subagent and report `no spec available` in the final result.

### 3. Identify the standards sources

Discover applicable repository documents such as `AGENTS.md`, `CODING_STANDARDS.md`, and `CONTRIBUTING.md`. Read every standards source that applies to the selected scope.

On top of whatever the project documents, the Standards axis always carries the **smell baseline** below, a fixed set of Fowler code smells (_Refactoring_, ch.3). Two rules bind it:

- **The project overrides.** A documented project standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic (for example, "possible Feature Envy"), never a hard violation. Skip anything tooling already enforces.

Each smell reads _what it is_ -> _how to fix_; match it against the complete review scope:

- **Mysterious Name** — a function, variable, or type whose name does not reveal what it does or holds. -> rename it; if no honest name comes, the design is murky.
- **Duplicated Code** — the same logic shape appears in more than one location. -> extract the shared shape and call it from both.
- **Feature Envy** — a method that reaches into another object's data more than its own. -> move the method onto the data it envies.
- **Data Clumps** — the same few fields or parameters keep travelling together. -> bundle them into one type and pass that.
- **Primitive Obsession** — a primitive or string stands in for a domain concept that deserves its own type. -> give the concept its own small type.
- **Repeated Switches** — the same `switch` or `if` cascade on the same type recurs. -> replace it with polymorphism or one map both sites share.
- **Shotgun Surgery** — one logical behavior is scattered across many files. -> gather what changes together into one module.
- **Divergent Change** — one file or module serves several unrelated reasons to change. -> split it so each module changes for one reason.
- **Speculative Generality** — abstraction, parameters, or hooks exist for needs the spec does not have. -> delete them and inline until a real need appears.
- **Message Chains** — long `a.b().c().d()` navigation exposes structure the caller should not depend on. -> hide the walk behind one method on the first object.
- **Middle Man** — a class or function mostly delegates onward. -> remove it and call the real target directly.
- **Refused Bequest** — a subclass or implementer ignores or overrides most of what it inherits. -> drop the inheritance and use composition.

### Severity scale

Use this scale independently within both review axes:

- **critical** — enables catastrophic security compromise or destructive data loss, or makes the application unable to build, start, migrate, or complete its essential workflow;
- **high** — leaves required behavior substantially missing or wrong, creates a serious correctness or authorization failure, or violates a documented hard standard with a likely major defect;
- **medium** — causes a contained behavioral, reliability, scope, or documented-standards problem that should be corrected before completion but does not make the application broadly unusable;
- **low** — a concrete non-blocking standards, maintainability, smell, polish, or narrow spec-alignment finding that still warrants correction.

Severity describes impact, not confidence. Omit speculative findings rather than lowering their severity.

### 4. Run both dedicated review axes with bounded context

Launch `standards-code-reviewer` and `spec-code-reviewer` concurrently for independent assignments. Use the dedicated agents and OpenCode's default model. If the user confirmed that no spec exists, skip only the Spec axis and never substitute guessed intent.

- **Full coverage, not one huge prompt.** The orchestrator keeps the complete target and exclusion manifests and authority index. Define review units per axis by files, exact ranges, and, for Spec, requirement IDs or source ranges. A small scope can be one unit per axis. For a large scope, split early rather than relying on compaction. If the effective context limit is known, leave headroom for tool output and findings; otherwise use smaller units. Never assume a fixed model limit or compaction threshold.
- **Account for cross-file behavior.** Plan explicit units for requirements or standards spanning multiple files, including missing behavior that has no obvious file. Assign shared dependencies and integration boundaries deliberately. Keep a coverage matrix linking files and applicable authority to units. Review all applicable requirements and rules across the assignments; do not sample or quietly drop files or requirements.
- **Give each reviewer a self-contained assignment.** Include the project root, unit ID, exact target scope, relevant exclusions and reverse dependencies, exact applicable authority paths and sections, the relevant cross-cutting rules, and the severity scale. Provide the relevant standards and smell definitions to Standards units; provide exact requirement citations and any relevant conflicting authorities to Spec units. Have reviewers read the source sections they need; do not paste the entire project, full authority corpus, or previous transcripts into every prompt. Authority and dependency files outside target scope are context only.
- **Collect usable evidence promptly.** Each result includes the unit ID and axis, inspected paths/ranges and requirements or rules checked, exact evidence and authority citations, impact, severity, and any gaps. Standards separates hard violations from smells and suppresses tooling-enforced or project-endorsed cases. Spec distinguishes missing, partial, unexpected, or incorrect behavior and explicitly flags authority conflicts. The orchestrator assigns or preserves stable `STD-###` and `SPEC-###` IDs, deduplicating within each axis but not merging the axes. Optional suggestions are not blockers.
- **Report against one consistent snapshot.** Record relevant file revisions or content fingerprints without requiring Git. Checkpoint completed results and shared dependencies in an orchestrator-owned review ledger, preferably in task state; if local persistence is needed, use only an authorized review artifact outside the review targets. Do not write into reviewed files or use `.temp/subagents.md`. If the reviewed contents or authorities change while a unit is in flight, do not silently combine stale and current evidence.

### 5. Validate, report, and stop

Validate the coverage matrix and the evidence actually returned, not launch acknowledgements. For an incomplete unit (missing evidence or coverage, interruption, or compaction), retry **only the missing unit once**, splitting it into smaller, fresh assignments if needed. Keep completed units. If coverage is still missing after that retry, report the exact gaps as **inconclusive**; do not escalate into a full rerun, claim a clean axis, or repeat the retry. A confirmed unresolved finding remains open.

Present the exact review roots, included-file count, exclusion manifest, and unreviewable targets first. Then report separately under `## Standards` and `## Spec`, with coverage status and findings ordered critical to low. Preserve evidence and authority references. If Spec was skipped, state `no spec available` under its heading. End with one line giving finding totals and the worst issue per axis, if any. Do not choose one winner across axes.

This manual skill is **review-only** and ends after reporting; it has no automatic repair or review-fix loop. If the user later requests verification of fixes and a prior ledger is available, establish the new snapshot, recheck open findings and units affected by changes to code, dependencies, or authorities, and carry forward unaffected evidence only when it is still valid. Report what was rechecked versus carried forward. If there is no trustworthy baseline, or the user explicitly asks for a fresh full review, do not present a targeted recheck as full coverage. Do not start another pass on your own.

## Why two axes

A project can pass one axis and fail the other:

- Code can follow every standard while implementing the wrong product: **Standards pass, Spec fail.**
- Code can implement the specification while breaking project conventions: **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
