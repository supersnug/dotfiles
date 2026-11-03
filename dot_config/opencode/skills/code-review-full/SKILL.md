---
name: code-review-full
description: Manually review an entire project or explicit paths along Standards and Spec axes without requiring Git history or a comparison reference. Use for non-Git projects, full-project audits, or reviews where no diff is appropriate.
disable-model-invocation: true
---

Full-scope, two-axis review of a project or user-selected paths:

- **Standards** — does the selected project code conform to the project's documented coding standards?
- **Spec** — does the selected project faithfully implement its project-level specifications?

Both axes run as dedicated **parallel one-shot subagents** so they do not pollute each other's context, then the orchestrator aggregates their findings. Use `standards-code-reviewer` for the Standards axis and `spec-code-reviewer` for the Spec axis. Review subagents remain read-only: they do not edit code, invoke skills, or communicate through `.temp/subagents.md`. They may delegate one bounded evidence-gathering task to `research` or `explore` under the restrictions in their agent prompts; they remain responsible for the complete axis review.

This is a manually invoked workflow. Do not invoke it on behalf of a user or from another agent or skill. If the caller is not the user, return `invalid-agent-caller` without beginning a review.

Use concurrent foreground `subagent` calls when review results are the next required work. If independent orchestrator work remains, use `background: true`, retain each returned `sessionID`, and consume completion notifications without polling. A launch acknowledgement is not a completed review. Keep the reviewed scope stable and collect both completed axis results before aggregation or repair.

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

### 4. Spawn both dedicated subagents in parallel

Launch `standards-code-reviewer` and `spec-code-reviewer` concurrently. Do not substitute a generic subagent when the dedicated agent is available. The dedicated agents use OpenCode's default model; do not provide a model override when invoking them.

Give both dedicated agents the project root, exact review-target manifest, exact exclusion/unreviewable manifest, and instruction to inspect the complete manifest without sampling. Each agent must account for every manifest entry and report any file it could not inspect. It may read authority documents identified by the orchestrator, but it must not expand the target manifest.

**`standards-code-reviewer` prompt** — include:

- The complete review and exclusion manifests.
- Every standards-source path found in step 3, plus the smell baseline pasted in full.
- The complete severity scale above.
- The brief: "Review every file in the target manifest. Report, per file and line where relevant: (a) every violation of a documented standard, citing the standards file and rule; and (b) each actionable baseline smell, naming the smell and quoting the relevant code. Give every finding a stable `STD-###` ID and one explicit severity: `critical`, `high`, `medium`, or `low`. Order findings from critical to low. Distinguish hard documented-standard violations from smell judgement calls. Project standards override the baseline. Skip rules already enforced by tooling. End with coverage counts for inspected, unreviewable, and omitted manifest entries. Do not sample or stop after finding representative examples."

**`spec-code-reviewer` prompt** — include:

- The complete review and exclusion manifests.
- The paths and complete contents of every applicable specification authority.
- The complete severity scale above.
- The brief: "Review every file in the target manifest against all applicable specification authorities. Report: (a) requirements that are missing or partial; (b) behavior that was not asked for; and (c) requirements that appear implemented incorrectly. Give every finding a stable `SPEC-###` ID and one explicit severity: `critical`, `high`, `medium`, or `low`. Order findings from critical to low. Quote the specification source and line for every finding. Report material conflicts between authorities rather than choosing one. End with coverage counts for inspected, unreviewable, and omitted manifest entries. Do not sample or stop after finding representative examples."

If the user confirmed that no spec exists, skip only the Spec subagent. Never replace it with guessed intent.

### 5. Validate and aggregate

Reject an axis result as incomplete if it sampled the project, omitted a manifest entry without explanation, failed to read required authority context, or produced a finding without its axis-specific stable ID and explicit severity. Resume or rerun that axis before aggregation.

Present the exact review roots, included-file count, exclusion manifest, and unreviewable targets first. Then present the two reports under `## Standards` and `## Spec`, verbatim or lightly cleaned. Do not merge or rerank findings; preserve each axis's critical-to-low ordering. If the Spec axis was skipped, state `no spec available` under its heading.

End with one line giving total findings per axis and the worst issue within each axis, if any. Do not choose one winner across axes.

## Why two axes

A project can pass one axis and fail the other:

- Code can follow every standard while implementing the wrong product: **Standards pass, Spec fail.**
- Code can implement the specification while breaking project conventions: **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
