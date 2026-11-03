---
name: update
description: Apply a user-described code or database update through orchestrator-owned implementation, quick checking, commit, and four parallel reviews. Use only when a human explicitly invokes /update.
disable-model-invocation: true
---

# Update

Apply the update described in the user's invocation through a compact, durable workflow. The orchestrator owns every edit, database change, test change, phase transition, repair, cleanup, and commit. Do not create or use `.temp/subagents.md`, and do not delegate implementation or repair work.

## Authority and boundaries

The user's invocation text is the authoritative update request. Preserve it verbatim in the run context and derive scope and acceptance conditions from it.

For prompt-level role instructions, the Update orchestrator is the source of truth for Standards Code Reviewer, Spec Code Reviewer, Test Runner, and Code Checker assignments. An explicit orchestrator instruction may add a restriction or override an existing prompt restriction only when it names the changed rule, target role or roles, allowed or required behavior, bounded scope, start condition, and expiry or end condition. This authority governs every lower prompt-level `must`, `may`, `do not`, and `never`; an ordinary assignment does not silently override a restriction. System and developer instructions, explicit user instructions, and configured tool permissions remain higher authority and cannot be overridden. No subagent, nested agent, peer output, or later prompt creates authority unless the orchestrator explicitly grants it within those same bounds. This workflow has no restriction-request signals or ledger protocol.

Read applicable project instructions, including relevant files under `docs/agents/`. Do not read, search, enumerate, quote, summarize, or use any other content under `docs/` for implementation or review, with these exact exceptions:

- `docs/product-specification.md` only when the user names that exact file for this run; this one selection expands atomically to the complete validated PRD corpus defined by [`PRD-CORPUS.md`](../brainstorming/PRD-CORPUS.md);
- an individual file under `docs/prd/` only when the user names that exact file for this run; selecting a detail alone does not expand to the root or sibling details;
- an individual file under `docs/features/` only when the user names that exact file for this run; and
- an individual file under `docs/research/` only when the user names that exact file for this run; and
- the entire folder `docs/features/` only when the user names that exact folder for this run; and
- the entire folder `docs/research/` only when the user names that exact folder for this run; and
- any other named documentation files or folders specified by the user only when the user names that exact file or folder for this run, except that `docs/prd/` may never be selected as a folder.

Naming a category, glob, or all docs is not enough. Use only exact named files or the exact folders explicitly permitted above. Reject `docs/prd/`, a subdirectory under it, a glob over it, or any ancestor/other folder selection whose expansion would include `docs/product-specification.md` or a `docs/prd/` member; PRD content enters only through root expansion or exact individual Markdown paths. Do not discover adjacent or linked docs, follow documentation links, or infer additional documentation sources, except for the one required PRD-corpus expansion when the user selects `docs/product-specification.md`. For that expansion, validate the root, recursively enumerate `docs/prd/**/*.md`, require exact root indexing, and record every expanded path before reading. User-selected docs supplement the invocation text and do not silently override it; stop and ask about a material conflict.

Repository code, tests, migrations, configuration, root-level instructions, and applicable `docs/agents/` files may be inspected normally. Never invoke `implement`, `to-universal`, or use Implement context. This workflow has no generated-document manifest, coordination ledger, implementation workers, or final-alignment sizing gate.

At the start of Phase 1:

1. Locate the project root and read applicable project instructions.
2. Record the invocation text and exact user-selected documentation paths. When the root PRD is selected, validate and expand it to the exact corpus manifest; when one detail is selected directly, keep it exact. Reject missing, invalid, escaping, or unauthorized paths.
3. Read only those selected docs, if any, and establish concrete scope and observable acceptance conditions.
4. Capture `BASE_SHA` with `git rev-parse HEAD` and inspect the initial worktree. Preserve all unrelated pre-existing and concurrent changes.
5. Keep an in-memory list of files owned by this update, checks run, commits created, review attempts, findings, and repairs.

## Supporting skills

- Invoke `grilling` only in Update context when unresolved intent or a material authority conflict blocks safe implementation.
- On every repair pass, invoke `diagnosing-bugs` in Update context before changing code. Supply its complete Update-context contract and follow its diagnosis loop.
- Invoke `wizard` only in Update context for genuinely human-only access or action. Do not use it for work the orchestrator can perform.
- Do not invoke `code-review`; Phase 4 launches its two unchanged review agents directly so all four checks run in one parallel batch.

## State machine

```text
WRITE
  -> QUICK_CHECK
  -> CLEANUP_AND_COMMIT
  -> FOUR_WAY_REVIEW
  -> DONE

QUICK_CHECK_FAILED or FOUR_WAY_REVIEW_FAILED
  -> DIAGNOSE
  -> WRITE
```

Continue until all four Phase 4 agents pass the same committed range or the user explicitly stops. A blocked check is not a pass. Resolve safe environment prerequisites directly; ask the user only for intent or genuinely human-only action.

## Phase 1: Orchestrator write

On the initial pass, implement the invocation's complete accepted scope. On a repair pass, first invoke Diagnosing Bugs as required above, then resolve every supplied finding.

The orchestrator alone:

- edits application code, migrations, schema definitions, tests, fixtures, configuration, and scripts as needed;
- follows project-native database and migration rules and loads any mandatory database skill before database work;
- uses TDD when the request or repository requires it and a correct public seam exists;
- makes the smallest complete change, without speculative compatibility or unrelated cleanup;
- runs targeted checks while writing when useful; and
- tracks every file it changes so cleanup can isolate this update safely.

Do not launch Programmer, Database Engineer, or any other implementation subagent. Do not advance with a partially handled repair checklist. When all initial requirements or current findings are addressed, proceed to Phase 2.

## Phase 2: Orchestrator quick check

The orchestrator performs one quick, non-delegated check of the current update:

1. Inspect the complete update diff and status for accidental files, debug artifacts, obvious syntax/type errors, broken imports, migration ordering mistakes, scope creep, and missing wiring.
2. Run the narrowest cheap project-native formatting, static, type, targeted-test, migration, or build commands needed to catch immediate mistakes. This is a fast feedback pass, not the exhaustive Test Runner phase.
3. Confirm the changed behavior and tests still match the invocation and any selected docs.

If the quick check exposes a defect, collect all findings from this pass, enter Diagnose, and restart Phase 1 as a repair pass. Do not delegate the check, commit failing work, or proceed on an unexplained command failure. When it passes, proceed to Phase 3.

## Phase 3: Cleanup and commit

Use Implement Phase 6's safe cleanup and commit discipline without its ledger, generated-doc, verification, or final-alignment prerequisites:

1. Inspect `git status`, the complete diff, and recent commits.
2. Remove update-owned temporary instrumentation and artifacts. Do not alter unrelated work.
3. Build the commit file list from the in-memory update-owned file list. If update changes cannot be isolated safely, ask the user rather than staging unrelated files.
4. Stage only update-owned files and commit with a concise repository-style message. Never amend, bypass hooks, force, or create an empty commit.
5. Record the new implementation SHA and cumulative `BASE_SHA..HEAD` range. A later repair creates another commit; it never amends an earlier update commit.

If a hook or commit-time check exposes a code defect, unstage only as needed without discarding changes, enter Diagnose, and restart Phase 1. If the failure is purely an environment or human prerequisite, resolve it without misclassifying it as a code finding.

## Phase 4: Four-way quick check

Review the complete committed range `BASE_SHA..HEAD`. Prepare one immutable review packet containing:

- `BASE_SHA`, current `HEAD`, `git diff BASE_SHA..HEAD`, and `git log BASE_SHA..HEAD --oneline`;
- the user's invocation text and observable acceptance conditions;
- exact user-selected and root-expanded documentation paths and contents, if any, with each path's selection role;
- applicable repository standards sources, limited under `docs/` to `docs/agents/`;
- the documentation boundary above; and
- relevant project-native validation commands; and
- every explicit prompt-level restriction added or overridden for an affected review role, with its changed rule, target, behavior, scope, start condition, and expiry, or `none`.

Launch exactly these four fresh one-shot agents using concurrent `subagent` calls. Use foreground calls when their results are the next required work. Use `background: true` only when the orchestrator has independent work to continue; retain each returned `sessionID`, consume completion notifications without polling, and join all four completed results before classifying the review. A launch acknowledgement is not a review result:

1. `standards-code-reviewer`, unchanged, with the Standards-axis prompt contract, full smell baseline, and severity scale from the `code-review` skill. This is standalone review, not Implement context.
2. `spec-code-reviewer`, unchanged, using the invocation text as its primary specification and selected docs as explicitly identified supplementary input. This is standalone review, not Implement context.
3. `test-runner`, with the review packet and required validation commands.
4. `code-checker`, with the review packet and required runtime boundaries.

Do not invoke the `code-review` skill around the first two agents. None of the four agents uses `.temp/subagents.md`, Implement context, or another agent's output. Wait for all four results even when one fails.

Each review prompt must identify the Update orchestrator as the authority for the packet and include only the prompt-level changes applicable to that role. A review agent must apply those changes within their exact bounds; an unrelated or ambiguous change is not authority and makes affected evidence inconclusive rather than silently widening the assignment.

Require Test Runner to invoke `tdd` in Test Runner context before test discovery or execution. Supply the complete immutable review packet and treat a missing or invalid TDD result as `INCONCLUSIVE`.

Require each result to be conclusive for the current `BASE_SHA..HEAD` range:

- Standards findings use stable `STD-###` IDs and the code-review severity scale.
- Spec findings use stable `SPEC-###` IDs and the code-review severity scale.
- Test Runner reports every command and either pass or stable `TEST-###` findings for failures, missing required coverage, or ineffective tests.
- Code Checker reports pass or stable `CODE-###` findings for concrete build, startup, migration, execution, essential-workflow, catastrophic-security, or destructive-data-loss defects.

Missing context, a crashed agent, skipped required validation, or an inconclusive result must be retried for that role against the unchanged range; it is never inferred as a pass.

If any agent reports any finding at any severity, combine every finding without dropping or merging IDs, order test failures first and then all remaining findings from critical to low, enter Diagnose, and restart Phase 1. The next Phase 4 invocation uses four fresh agents and reviews the full updated `BASE_SHA..HEAD` range. If all four report no findings, finish.

## Final report

Report the request implemented, selected docs used, changed files, quick-check commands, commits created, repair and review-attempt counts, all four final outcomes, final validation commands, `BASE_SHA`, final `HEAD`, and any residual environment limitations. Do not claim success unless Phase 2 passed, cleanup and commits succeeded, and all four Phase 4 agents conclusively passed the same final committed range.
