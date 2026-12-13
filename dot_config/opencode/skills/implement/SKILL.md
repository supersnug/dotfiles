---
name: implement
description: Implement docs/.generated with the complete PRD corpus rooted at docs/product-specification.md through coordinated coding, testing, repair, runtime review, and final code review. Use when asked to implement generated universal feature documentation.
disable-model-invocation: true
---

# Implement

Implement the complete specification in `docs/.generated/` through a durable state machine. The orchestrator running this skill owns phase transitions. Agents perform scoped work and communicate through `.temp/subagents.md`.

Use event-driven subagents. Each coding cycle creates one fresh Programmer instance and one fresh Database Engineer instance, launches them concurrently, retains their child session IDs, and sends later concrete requests to those same instances with OpenCode follow-up prompts. A coding cycle is the initial Phase 1 coding pass or one numbered repair pass entered from Phase 3. Test Engineer and Runtime Code Reviewer are one-shot, meaning each invocation runs concurrently against the same implementation diff. The orchestrator retains their child session IDs for the active verification batch only so a concrete human-action resolution can be delivered through a targeted follow-up prompt. The orchestrator owns coordination, phase decisions, final alignment, and cleanup.

### V2 subagent execution

Use the `subagent` tool with `agent`, `description`, and a self-contained `prompt`. Preserve configured agent models by omitting `model` unless the user explicitly requests an override. Retain the returned `sessionID`; all references below to a retained task ID mean this child session ID. A multi-prompt is a follow-up `subagent` call with that same `sessionID`, not a fresh launch.

Foreground calls return completed results and may run concurrently. Use `background: true` only when independent orchestrator work can continue. Background launches return immediately; process their completion notifications without polling or sleeping. Track each pending child and its active prompt turn. A launch acknowledgement is not `WORKER_FINISHED`, a ledger result, or a phase pass. Resume a retained child only after its previous prompt turn has completed. Join every required result before advancing a phase, changing its reviewed diff, retiring a session, or reporting completion. When no independent work remains, await notifications rather than manufacturing work. Workers continue to use the ledger's existing exact-span protocol; completion notifications transport their results, not live peer messages.

## Authorities

Before inspecting generated documents, read these local read and validation authorities:

- [GLOBAL-UNIVERSAL-FORMAT.md](./GLOBAL-UNIVERSAL-FORMAT.md)
- [FEATURE-UNIVERSAL-FORMAT.md](./FEATURE-UNIVERSAL-FORMAT.md)
- [FEATURE-FILE-UNIVERSAL-FORMAT.md](./FEATURE-FILE-UNIVERSAL-FORMAT.md)
- [PRD-CORPUS.md](../brainstorming/PRD-CORPUS.md)

Implement has no increment format and must not load Wayfinder's or To Universal's increment format. It may check exact generated links into `docs/increments/` and `docs/features/` for existence and regular-file type, but may not open, glob, search, enumerate, or follow symlinks into those directories.

Build and preserve exactly two downstream source manifests:

1. The **authoritative manifest** contains every regular file under `docs/.generated/`, every member of the validated PRD corpus or its approved complete-absence status, and every path listed in the root universal's optional `Authoritative Sources` section.
2. The **supplementary manifest** contains every exact `docs/research/` file linked in the root universal's `Sources` section and every path listed in its optional `Low-Priority Sources` section. Do not add research files that appeared after generation.

The supplementary distinctions To Universal used while generating files are intentionally absent. Implement never infers or reconstructs whether a listed source was read during generation. A path may occur only once and in only one additional-source section; duplicates or authoritative/supplementary overlap are structural errors.

Treat `docs/.generated/` as the implementation specification, not as generated output to rewrite. Do not invoke `to-universal` or modify the generated tree during implementation.

`docs/product-specification.md` and every valid `docs/prd/**/*.md` detail form the project requirements document (PRD). They have no universal format, but their membership, paths, root links, and co-authority must validate against `PRD-CORPUS.md`.

The PRD corpus is immutable input for the complete Implement run. Neither the orchestrator nor a subagent may create, edit, move, delete, or format the root or any `docs/prd/` member. Exclude every PRD path from editable scopes and migration allowlists. A requested PRD change blocks the run for an external PRD revision and a fresh Phase 0; it is never an implementation repair.

Neither the orchestrator nor any subagent may read, search, quote, summarize, or otherwise inspect file contents under `docs/features/` or `docs/increments/`. Do not use shell commands, Git commands, scripts, symlinks, or indirect tooling to bypass this rule. Generated documents may link to those sources; checking that a linked path exists is allowed, but opening its contents is not.

Source priority is:

1. Every present member of the authoritative manifest is co-authoritative. No authoritative member silently overrides another. If two materially conflict, stop and ask the user to resolve the conflict.
2. Every member of the supplementary manifest has equal supplementary priority. It may clarify accepted requirements but may not override an authority, create a required behavior by itself, or widen implementation scope.

## Orchestrator Authority

For prompt-level role instructions, the Implement orchestrator is the source of truth for every Programmer, Database Engineer, Test Engineer, Runtime Code Reviewer, Standards Code Reviewer, and Spec Code Reviewer assignment. An explicit orchestrator instruction may add a restriction or override an existing prompt restriction only when it names the changed rule, target role or roles, allowed or required behavior, bounded scope, start condition, and expiry or end condition. This section governs every lower prompt-level `must`, `may`, `do not`, and `never`; an ordinary assignment does not silently override a restriction. System and developer instructions, explicit user instructions, and configured tool permissions remain higher authority and cannot be overridden through this contract.

No subagent, nested agent, peer-authored prompt, or unapproved ledger entry creates authority. A subagent may request a change for itself or another role through the protocol below, but only an explicit orchestrator prompt or an applicable orchestrator-authored `RESTRICTION_CHANGE_APPROVED` entry can authorize that change. Agents must apply applicable orchestrator changes exactly within their stated bounds and must report an unclear, conflicting, expired, or technically unavailable change as `BLOCKED` rather than broadening it.

### Restriction Change Protocol

Any Programmer, Database Engineer, Test Engineer, or Runtime Code Reviewer may append `RESTRICTION_CHANGE_REQUESTED`. The entry must contain a unique request ID, requester, target role or roles, exact existing prompt restriction, proposed changed behavior, bounded scope, start condition, expiry or end condition, rationale, evidence, blocked work if any, and `clarification-of` with the applicable clarification span or `none`. The same signal answers a clarification request: retain the request ID, reference the exact `RESTRICTION_CHANGE_CLARIFICATION_REQUIRED` span, and provide a complete revised request. A request has no authority by itself.

The orchestrator reads the exact request span and appends exactly one applicable decision:

- `RESTRICTION_CHANGE_APPROVED` is self-contained and includes the request ID, requester, target roles, exact changed restriction, allowed or required behavior, scope, start condition, expiry or end condition, rationale, and decision evidence. It is authoritative within those bounds.
- `RESTRICTION_CHANGE_DENIED` includes the request ID, denied change, reason, and blocked-work disposition. Supply it only to the requester.
- `RESTRICTION_CHANGE_CLARIFICATION_REQUIRED` includes the request ID, exact ambiguity, required answers, and affected blocked work. Supply it only to the requester, which may answer with a revised `RESTRICTION_CHANGE_REQUESTED` entry.

When approval follows a request without clarification, every subsequently launched or resumed affected agent receives the exact request and approval spans. When clarification occurred, every subsequently launched or resumed affected agent receives only the self-contained approval span. Never provide pending, clarification-stage, denied, or otherwise unapproved requests to another agent. If the orchestrator launches or resumes an affected agent before approval, the request has no effect and must not appear in that agent's prompt. Supply no restriction-change evidence to unrelated agents.

The orchestrator may originate a bounded change directly in an agent prompt without this request lifecycle, using the same explicit fields. A direct subagent request still requires orchestrator approval. Applicable approvals remain in force for every affected later prompt until their recorded expiry; omission from a later affected prompt does not revoke them, so the orchestrator must supply them consistently.

## Skill Invocation Policy

While this workflow is active, optional supporting-skill invocation by the orchestrator and subagents is limited to `grilling`, `diagnosing-bugs`, `tdd`, `wizard`, and `code-review`, subject to these narrower rules:

- Only the orchestrator may invoke `grilling`. Invoke it in Implement context with `RUN_ID`, current phase, the exact implementation decision, applicable ledger spans, complete authoritative and supplementary manifests, and blocked work. Subagents return unresolved intent or ambiguity as `BLOCKED` and never invoke Grilling themselves.
- Programmer and Database Engineer may invoke `diagnosing-bugs` when diagnosing an implementation, test, database, integration, runtime, or alignment failure. Phase 3 requires it in Implement context before they change code. Each invocation must supply `RUN_ID`, phase and coding-cycle identifier, caller role, exact assignment span, complete applicable ordered finding checklist, red evidence or explicit absence, exact authority references, acceptance conditions, editable scope or migration allowlist, complete authoritative and supplementary manifests, validation commands, and known blockers.
- Test Engineer must invoke `tdd` in Test Engineer context after loading its assignment and required authorities and before test discovery or execution. No other subagent invokes `tdd`.
- Test Engineer and Runtime Code Reviewer work independently. Neither sends requests to, waits for, or consumes results from the other; both return only to the orchestrator.
- The orchestrator may invoke `diagnosing-bugs` in Implement context when it directly diagnoses a workflow or verification failure, supplying the same run, cycle, evidence, authority, scope, validation, and blocker contract with exact failure-evidence spans in place of a worker assignment span.
- Only the orchestrator may invoke `wizard`, and only for a task that requires human access, credentials, approval, dashboard interaction, physical action, another capability no agent can perform, or the user's explicit selection of system line-counter installation in the Final Alignment sizing gate. Subagents report human-only work through `REQUEST_HUMAN_ACTION` and never invoke the skill themselves.
- Only the orchestrator may invoke `code-review`, and only in Phase 7 after the implementation commit exists and every earlier phase has passed.
- No subagent may invoke `code-review` in any phase.
- Runtime Code Reviewer may not invoke any skill.
- Do not invoke `to-universal`, brainstorming, planning, architecture, research, or any other skill during this workflow, even when another instruction recommends it. Read required format authorities and project documents directly. If an unavailable skill would have been useful, continue with the applicable workflow instructions rather than substituting or invoking it.

## Required Agent Context

Every Programmer, Database Engineer, Test Engineer, and Runtime Code Reviewer instance must complete this protocol once, during its initial prompt, before inspecting or changing implementation code, migrations, tests, or diffs:

1. Enumerate every regular file recursively under `docs/.generated/`.
2. Read every enumerated file completely. Reading only `UNIVERSAL.md`, selected feature directories, linked files, or summaries is insufficient.
3. Read every supplied PRD corpus member completely in deterministic manifest order. Do not rediscover or omit detail members. If the user approved continuing without any PRD, read that approval and limitation from `.temp/subagents.md`.
4. Read every other authoritative file supplied in the assignment's authoritative manifest. The orchestrator supplies the complete manifest; do not rediscover it from the root universal.
5. Read every file in the assigned supplementary manifest after all present authoritative files. Do not infer requirement scope from supplementary content.
6. Apply the source priorities above and report any material conflict among authoritative members instead of choosing a winner.
7. Append `CONTEXT_LOADED` with every authoritative-manifest path and status, generated file count, PRD root status, PRD detail count and per-path statuses or approved complete-absence span, every supplementary-manifest path and status, and any conflict or blocker; capture and return the helper's exact JSON span.

No subagent may begin its initial assigned work before recording `CONTEXT_LOADED`. A retained Programmer or Database Engineer instance reuses that loaded authority context for later multi-prompts in the same cycle and does not append duplicate `CONTEXT_LOADED` entries. Failure to load required context is `BLOCKED`, not permission to work from partial context.

## Phase 0: Validate and Pin

1. Locate the project root and read all applicable project instructions.
2. Require `docs/.generated/UNIVERSAL.md`. If it is absent, stop and ask the user to run the generation skill first.
3. Discover and validate the PRD corpus against `PRD-CORPUS.md`.
   - If the root is absent and any `docs/prd/**/*.md` file exists, report the orphan corpus and stop. Do not offer partial-corpus continuation.
   - If the root is absent and no detail member exists, warn the user that implementation will lack project-level PRD context and explicitly ask whether to continue or stop. Continuing must remain available.
   - Do not proceed until the user answers.
   - If the user continues, record `complete PRD absent by user-approved continuation` as a run limitation.
   - If the root exists, recursively enumerate every regular `docs/prd/**/*.md` file, validate exact root indexing and safe membership, and add the root plus every detail to the authoritative manifest in deterministic order.
   - Read each member as unstructured requirements. Do not require headings, ordering, metadata, or any content format beyond the corpus contract.
4. Parse the exact increment and research links under `Sources` plus the optional `Authoritative Sources` and `Low-Priority Sources` sections from the root universal, then build the two manifests above. Validate every listed external path before reading it:
   - Require the single increment provenance link to be a project-relative, existing regular file under `docs/increments/`. Check only that exact path and never open, enumerate, search, glob, or follow a symlink into the directory. This provenance link belongs to neither manifest.
   - Require every `Sources` research link to be a unique project-relative, existing regular Markdown file under `docs/research/`. These exact links enter the supplementary manifest.
   - Require every classified additional-source path to be a unique project-relative, existing regular file inside the project root. Reject symlink escapes, cross-manifest overlap, generated files, `docs/product-specification.md`, every path under `docs/prd/`, and every path under `docs/features/`, `docs/increments/`, or `docs/research/`.
   - Reject increment or research links outside `Sources`, and reject any path type other than the increment and research files inside `Sources`.
   - Stop and report every invalid or missing path together; do not silently omit it.
5. Validate the complete generated tree against Implement's three local generated-output read authorities:
   - Root, feature-universal, dynamic-file, flat-tree, file-count, custom-extension, navigation-link, source-link, and heading-order rules must pass.
   - Verify linked source paths without opening file contents under `docs/features/` or `docs/increments/`.
   - Do not repair invalid generated documents. Report exact violations and stop.
6. Read every present authoritative-manifest file completely, then every supplementary-manifest file completely. Do not discover additional sources or read forbidden source directories.
7. Compare every present authoritative member with every other. If they materially contradict, show the narrow conflict with paths and quotations from authoritative files only, then stop and ask the user to resolve it. Apply the supplementary rules without asking about supplementary disagreements.
8. Build an internal requirement manifest with stable provenance to every authoritative path, acceptance evidence, likely code areas, database implications, dependencies, supplementary context consulted, and any approved complete-PRD-absence limitation.
9. Capture `BASE_SHA` with `git rev-parse HEAD` and record the initial worktree status. Never overwrite, revert, stage, or commit unrelated pre-existing changes.
10. Choose a unique `RUN_ID` and append `IMPLEMENTATION_RUN_STARTED` with the objective, `BASE_SHA`, complete authoritative and supplementary manifests with per-path statuses, PRD root status, exact detail-member manifest or approved complete absence, initial worktree state, implementation scope, initial repair-cycle count of zero, Phase 7 invocation count of zero, and repair-gate state `automatic-budget-unused` to `.temp/subagents.md` using the serialized append protocol below. Capture and verify its exact JSON span and retain that run-start span for every later phase. Repair cycles and Phase 7 invocations are run-scoped and must be recorded under this same `RUN_ID`. The helper creates `.temp/` and the ledger when needed. Never truncate existing history.

Use this exact entry shape throughout:

```markdown
## <UTC timestamp> | <RUN_ID> | <agent-or-orchestrator> | <status>

- Assignment: <work or phase responsibility>
- Scope: <one project-relative directory for Programmer; relevant systems for others>
- Inputs: <spec paths, evidence, dependencies, and prior results>
- Result: <outcome, changed files, commands, or blocker>
- Next: <next state or `none`>
```

### Serialized Ledger Appends

The orchestrator and every Programmer, Database Engineer, Test Engineer, and Runtime Code Reviewer must write coordination entries only by invoking:

```bash
/home/sageg/.config/opencode/skills/implement/scripts/append-subagent-entry .temp/subagents.md <<'SUBAGENT_ENTRY'
## <UTC timestamp> | <RUN_ID> | <agent-or-orchestrator> | <status>

- Assignment: <work or phase responsibility>
- Scope: <one project-relative directory for Programmer; relevant systems for others>
- Inputs: <spec paths, evidence, dependencies, and prior results>
- Result: <outcome, changed files, commands, or blocker>
- Next: <next state or `none`>
SUBAGENT_ENTRY
```

- Pass exactly one complete entry on standard input per helper invocation.
- The first line must use four nonempty fields separated by this literal three-character ASCII sequence: `SPACE`, vertical bar (`U+007C`), `SPACE`. Do not substitute hyphens, Unicode bars, Markdown table delimiters, or a different field count. The fourth field is the signal/status name consumed by `inspect-subagents`.
- Never use Edit, apply_patch, Write, direct `>>` redirection, or a line/byte offset on `.temp/subagents.md`.
- Never ask a subagent to "append" without explicitly naming this helper in its recorded assignment and task prompt.
- The helper's file-descriptor lock serializes concurrent writers and appends each complete entry at the true EOF.
- On success the helper prints exactly one JSON object containing `path`, 1-based `offset`, `limit`, and `end`. The span excludes the separator blank line.
- After each helper invocation, read exactly the returned offset and limit to verify the entry. Do not search the ledger for the entry.
- The orchestrator records every returned span. Each initial task prompt supplies the exact cycle assignment span. Each later multi-prompt supplies that assignment span plus every new request or resolution span the worker must process, explicitly telling it to read the detailed instructions authored by the other agent from those exact ledger spans. Workers read only those coordination spans and return every span they create.
- Each affected initial or later prompt also supplies every applicable restriction-change span required by the Orchestrator Authority contract. Restriction-change spans do not authorize unrelated work and never replace the assignment span.
- Preserve full history and never record secrets.
- Determine active-run state by `RUN_ID`, agent, status, request ID, and recorded spans.

### Read-only Ledger Inspection

Use `/home/sageg/.config/opencode/skills/implement/scripts/inspect-subagents .temp/subagents.md` when a summary or signal-span index would make orchestration safer or more efficient. It reports file length, signal counts, and oldest-first `offset`, `limit`, and `end` metadata without printing signal bodies; the newest selected signal is at the bottom. It does not replace reading an exact span before acting on its contents, and its output alone never accepts or resolves a request, validates a result, or advances a phase.

The orchestrator may use the command for general inspection. Choose filters according to the question being answered:

- Use `-r <RUN_ID>` to exclude signals from prior or concurrent runs when inspecting active-run state.
- Add `-s <SIGNAL>` when tracing one lifecycle event, such as `REQUEST_PROGRAMMER`, `TESTS_FAILED`, or `WORKER_FINISHED`, so unrelated signal types do not consume the output window.
- Add `-u <user>` when validating what one author emitted or distinguishing orchestrator entries from `programmer`, `database-engineer`, `test-engineer`, or `runtime-code-reviewer` entries.
- Combine `-r`, `-s`, and `-u` when the expected run, signal, and author are all known; exact combined filters minimize accidental matches.
- Use `-n 10` to select the 10 most recent matching signals after filters are applied; those 10 are displayed chronologically from oldest to newest. Change `10` to the smallest count that covers the expected recovery window. The default is 25.
- Use one `-a` or `--all` to show every matching signal from the ledger's most recent run ID. The most recent run is determined from the bottom-most signal before `-s` or `-u` filtering; an explicit `-r` overrides automatic latest-run selection. Even one all option can have very long outputs on large files.
- Repeat the all option at least twice, such as `-aa`, `--all --all`, `-a -a`, or `-a --all`, only when matching signals across every run are genuinely required. Repeated all still honors explicit `-r`, `-s`, and `-u` filters and can also have very long outputs on large files.
- Add `--json` when the output will be consumed programmatically or used to recover spans. JSON exposes named `offset`, `limit`, and `end` fields, reports `order` as `oldest-first`, and avoids fragile parsing of the human-readable table.
- Use `-q`, `--quiet`, or `--short` for general ledger size, count, and summary-only inspection when file length and total or filtered signal counts are sufficient. Quiet mode omits the list, remains compatible with `-r`, `-s`, and `-u`, and is incompatible with `-n`, any use of `--all`, `--malformed`, and `--json`.
- Use `-m` or `--malformed` to display only malformed entries as their line `offset` and the signal label `MALFORMED`; header text is never printed. Malformed mode is incompatible with valid-signal selectors and filters.
- Use unfiltered output only for recent signal inspection. Do not treat the default 25 most recent signals as exhaustive.

Subagents may use this command only for recovery under the role-specific restrictions in their agent definitions. Normal assignments and requests still arrive through exact spans in task prompts.

### Human-only Task Handoff

Any subagent that discovers work requiring human-only access must append `REQUEST_HUMAN_ACTION` and return its exact JSON span. The orchestrator may originate the same signal for its own phase prerequisite, including user-approved line-counter installation in the Final Alignment sizing gate. The entry must contain a unique request ID, exact manual action, why it is human-owned, required account/dashboard/credential/approval/physical/system access, expected artifacts or values, secret classification for each value, safe verification evidence, and the work it blocks. Subagents must not invoke `wizard`, instruct the user directly, request secrets in chat, or claim the action completed.

The orchestrator adds every human-action request to the request registry but continues draining all independent Programmer and Database Engineer requests first. Before invoking a wizard, verify that the action is genuinely human-only or is the user's explicit line-counter installation choice in the Final Alignment sizing gate; if neither applies and an agent can perform it safely, route it through the normal targeted assignment protocol instead.

When only human-gated work remains, the orchestrator invokes `wizard` with `RUN_ID`, project root, request ID, the exact human-request path/offset/limit, expected outputs, secret classifications, verification contract, blocked work, and complete authoritative and supplementary manifests. After the skill returns, the orchestrator appends `WIZARD_READY` with the request ID, ephemeral script path, stage list, expected non-secret outputs, and verification instructions, then gives the user the command to run and pauses the workflow without marking it stopped.

After the user reports completion, the orchestrator verifies the expected evidence without printing, reading back, or recording secret values. On success append `HUMAN_ACTION_RESOLVED` with the request ID, verification evidence, and any safe artifact paths. Send a requesting agent's retained instance another prompt using its task ID with exact spans for the original assignment, human request, and resolution. For Programmer and Database Engineer this uses the active coding-cycle task ID; for Test Engineer and Runtime Code Reviewer it uses the active verification-batch task ID. For an orchestrator-originated request, resume the blocked orchestrator phase directly from the recorded resolution instead of invoking an agent. `WIZARD_READY`, user claims without verification, `BLOCKED`, and `WORKER_FINISHED` do not resolve a human-action request; only matching `HUMAN_ACTION_RESOLVED` does.

Delete an ephemeral wizard after successful verification unless the user explicitly requests a repeatable checked-in setup tool. No phase may advance while a human-action request remains unresolved.

## State Machine

Only the orchestrator advances state. The valid states are:

```text
IMPLEMENT
  -> PARALLEL_VERIFICATION
  -> VERIFICATION_JOIN
  -> FINAL_ALIGNMENT or FINAL_ALIGNMENT_SKIPPED
  -> CLEANUP_AND_COMMIT
  -> FULL_CODE_REVIEW
  -> DONE

TESTS_FAILED and/or RUNTIME_REVIEWER_FAILED
  -> DIAGNOSE_AND_REPAIR
  -> PARALLEL_VERIFICATION

FINAL_ALIGNMENT_FAILED
  -> DIAGNOSE_AND_REPAIR
  -> PARALLEL_VERIFICATION

FINAL_ALIGNMENT_SKIPPED
  -> CLEANUP_AND_COMMIT

CODE_REVIEW_FAILED
  -> DIAGNOSE_AND_REPAIR
  -> PARALLEL_VERIFICATION

REPAIR_PAUSED
  -> AWAIT_USER_CONTINUATION
  -> DIAGNOSE_AND_REPAIR or STOPPED

CODE_REVIEW_WARNING
  -> AWAIT_USER_CONTINUATION
```

`BLOCKED` is a recoverable coordination status regardless of author. A blocked, ambiguous, crashed, or unreachable agent does not stop the workflow. The orchestrator must evaluate the evidence, clarify work through the retained session, resolve prerequisites, or start another numbered repair cycle. Only an explicit user instruction to stop or cancel ends the workflow before success.

When a subagent cannot proceed, the orchestrator must inspect the reason and choose one of these actions:

1. Correct or clarify the assignment so the active phase agent can resume. For Programmer or Database Engineer, use the retained task ID; if it is unusable, start a new numbered repair cycle rather than replacing the worker inside the current cycle. A one-shot phase agent may receive a fresh instance only if it crashed or became unreachable.
2. Route a code or database failure into Diagnose and Repair.
3. Resolve an environment or sequencing prerequisite, then retry the interrupted phase.
4. Continue without an optional or `not-applicable` worker when the specification and project rules permit it.
5. Append `BLOCKED` with exact evidence when recovery cannot proceed immediately. If user input is required, ask for it and preserve the active run; do not declare the workflow stopped. Resume coordination or another numbered repair cycle when the prerequisite is available.

Never infer success from a missing, crashed, ambiguous, or blocked result.

Coordination statuses in `.temp/subagents.md` are exact uppercase values:

- `IMPLEMENTATION_RUN_STARTED`
- `PROGRAMMER_ASSIGNED`
- `DATABASE_ENGINEER_ASSIGNED`
- `TEST_ENGINEER_ASSIGNED`
- `RUNTIME_REVIEWER_ASSIGNED`
- `IMPLEMENTATION_COMMITTED`
- `TESTS_PASSED`
- `TESTS_FAILED`
- `TDD_VERIFICATION`
- `RUNTIME_REVIEWER_PASSED`
- `RUNTIME_REVIEWER_FAILED`
- `FINAL_ALIGNMENT_PASSED`
- `FINAL_ALIGNMENT_FAILED`
- `FINAL_ALIGNMENT_SKIPPED`
- `REPAIR_COMPLETE`
- `REPAIR_PAUSED`
- `REPAIR_CONTINUE_APPROVED`
- `CONTEXT_LOADED`
- `REQUEST_PROGRAMMER`
- `REQUEST_DATABASE_ENGINEER`
- `REQUEST_HUMAN_ACTION`
- `RESTRICTION_CHANGE_REQUESTED`
- `RESTRICTION_CHANGE_APPROVED`
- `RESTRICTION_CHANGE_DENIED`
- `RESTRICTION_CHANGE_CLARIFICATION_REQUIRED`
- `REQUEST_ACCEPTED`
- `REQUEST_RESOLVED`
- `WIZARD_READY`
- `HUMAN_ACTION_RESOLVED`
- `WORKER_FINISHED`
- `CODING_PHASE_COMPLETE`
- `VERIFICATION_PHASE_COMPLETE`
- `CODE_REVIEW_STARTED`
- `CODE_REVIEW_PASSED`
- `CODE_REVIEW_FAILED`
- `CODE_REVIEW_WARNING`
- `CODE_REVIEW_CONTINUE_APPROVED`
- `CODE_REVIEW_STOPPED`
- `CODE_REVIEW_PHASE_COMPLETE`
- `BLOCKED` - a recoverable condition; never a workflow state transition

Never treat `BLOCKED` as workflow-terminal. Only an explicit user instruction can stop or cancel an active run before successful completion.

For Programmer and Database Engineer, `WORKER_FINISHED` ends one prompt turn, not the retained subagent session. `CODING_PHASE_COMPLETE` ends the coding cycle and retires both retained task IDs; never resume them in a later cycle.

## Phase 1: Implement

Before creating assignments, read the exact retained run-start span and validate `IMPLEMENTATION_RUN_STARTED`, `RUN_ID`, `BASE_SHA`, both manifest initializations, and all zeroed run counters. A missing, mismatched, or malformed initialization is `BLOCKED`; do not infer it from later entries. Append separate `PROGRAMMER_ASSIGNED` and `DATABASE_ENGINEER_ASSIGNED` cycle entries with the serialized helper, include the validated run-start span in both, and use cycle identifier `initial` in this phase. Phase 3 owns every numbered repair-cycle assignment under the same assignment contract; a Final Alignment failure enters Phase 3 and never re-enters Phase 1 directly. Capture each assignment's JSON span before launching either worker.

Every assignment must include the complete authoritative manifest and complete supplementary manifest with their per-path statuses, including every PRD corpus member and its status. Remind each agent that `docs/features/` and `docs/increments/` are forbidden, `docs/prd/` is allowed only through the supplied authoritative manifest, every authoritative member is co-authoritative, and supplementary members may clarify but never create or override requirements.

Include every applicable restriction-change request and approval span, or the approval span alone after clarification, in each affected assignment and follow-up prompt. Include any direct orchestrator-originated prompt change using the complete bounded authority fields. Do not include pending or denied requests in another role's assignment.

- Give Programmer exactly one normalized project-relative directory. Use `.` only when the generated specification genuinely requires cross-project edits.
- Give Database Engineer an explicit list of project-relative migration files and/or migration directories it may edit. It may also append `.temp/subagents.md`. It may not edit schema files, application code, configuration, seeds, fixtures, tests, generated docs, or any other non-migration path. Always invoke it; it reports `not-applicable` without changing code when no database exists.

Launch fresh Programmer and Database Engineer instances with concurrent `subagent` calls using the V2 execution contract above. Each initial prompt must include `RUN_ID`, cycle identifier, exact ledger path, assignment offset and limit, any user-approval span required for complete PRD absence, and the serialized helper path. Retain each returned `sessionID` as that role's sole session for the active coding cycle. Each worker completes only the supplied prompt turn, appends `WORKER_FINISHED`, returns every created JSON span, and waits for no work itself.

### Coding-Team Mailbox

The orchestrator maintains an in-memory request registry keyed by unique request ID. Populate it from every returned `REQUEST_PROGRAMMER`, `REQUEST_DATABASE_ENGINEER`, and `REQUEST_HUMAN_ACTION` span. A code or database request is honored only when:

1. After the target's previous prompt turn completes, the orchestrator calls the `subagent` tool with the target's retained `sessionID` and another prompt naming the request ID, original cycle-assignment span, and exact request path, offset, and limit.
2. The prompt tells the target to read the detailed instructions authored by the other agent from that exact `.temp/subagents.md` request span rather than relying on a restated summary.
3. The worker returns exact `REQUEST_ACCEPTED` and `REQUEST_RESOLVED` spans carrying the same request ID.

`BLOCKED`, `WORKER_FINISHED`, or a direct-response claim does not resolve a request. If a worker creates another request while resolving one, add it to the registry. Group pending requests by target. When both queues are non-empty, resume both retained task IDs concurrently with one multi-prompt each; otherwise resume only the target with concrete work. Never create a replacement worker to deliver a request. Every prompt turn must return a prompt-turn-terminal `WORKER_FINISHED` span or recoverable `BLOCKED` span.

Maintain a separate restriction-change registry keyed by request ID. Add every returned `RESTRICTION_CHANGE_REQUESTED` span, evaluate it directly, and append approval, denial, or clarification before completing the phase. Deliver denial or clarification only to the requester's retained task ID. A clarification response updates the same registry item and requires a new decision. Deliver an approval to every affected retained worker whose remaining work falls within its bounds, following the request-plus-approval or approval-only rule above. A restriction request for a role without an active retained task remains recorded for its next affected assignment. Do not treat `WORKER_FINISHED`, `BLOCKED`, silence, or a direct-response statement as a restriction decision.

Human-action requests follow the Human-only Task Handoff. Drain independent agent-owned queues before invoking `wizard`. Keep the registry open until every human request has matching `HUMAN_ACTION_RESOLVED` evidence and its requesting retained worker has received a multi-prompt with that resolution.

Repeat targeted multi-prompts against the retained task IDs until both registries reach a fixed point: every discovered code, database, and human request has matching acceptance and resolution spans; every restriction request has a conclusive approval or denial after any required clarification; every sent prompt returned; and no unresolved blocker remains. Do not perform an additional broad ledger scan; use the helper-authored spans returned by each prompt turn. Missing, malformed, duplicate-ID, wrong-target, or contradictory spans are recoverable coordination failures and must be clarified with another prompt rather than ignored.

Never create a second Programmer or Database Engineer instance inside the same coding cycle. If a retained task ID is lost, crashed, or cannot accept another prompt, preserve its evidence, append a recoverable `BLOCKED`, and enter Phase 3 for a new repair cycle with fresh instances for both roles. Phase 3 alone increments the shared repair-cycle counter.

At the fixed point, the orchestrator inspects the current diff and worker results, then appends `CODING_PHASE_COMPLETE` with result `success` and exact spans for both role assignments and their terminal worker evidence. Capture its span, retire both cycle task IDs, and advance to Phase 2.

Use TDD where any authoritative-manifest member provides a correct, pre-agreed seam. During implementation, workers run narrow typechecks and targeted tests when useful, but Test Engineer owns authoritative verification.

## Phase 2: Parallel Test and Runtime Review

Append separate `TEST_ENGINEER_ASSIGNED` and `RUNTIME_REVIEWER_ASSIGNED` entries, capture both spans, and launch fresh `test-engineer` and `runtime-code-reviewer` agents with concurrent `subagent` calls against the same current diff boundary. Retain both returned `sessionID` values until this verification batch has conclusive results or is abandoned for repair. Neither assignment may ask its agent to communicate with, request, wait for, or consume output from the other agent. Do not change the implementation diff while either verification prompt is running.

Invoke Test Engineer once with the exact ledger path, offset, limit, `RUN_ID`, `BASE_SHA`, current diff boundary, complete authoritative and supplementary manifests, read statuses, and project-required validation commands. Require it to invoke `tdd` in Test Engineer context before test discovery or execution.

- Test Engineer dynamically discovers project-native validation from instructions, manifests, CI, lockfiles, and test configuration.
- It uses TDD Test Engineer context to build the authority-derived seam matrix, audit test quality and sensitivity, capture red evidence, and produce repair briefs while remaining read-only.
- It runs targeted checks first, then all required formatting, static analysis, typechecking, tests, builds, database checks, integration checks, and smoke checks that the project defines.
- On the first failed command or failed test, it appends `TESTS_FAILED` with the exact command and concise evidence, then stops running checks whose results would be meaningless. It also appends `TESTS_FAILED` when required coverage is missing or ineffective even if existing commands are green.
- It appends `TESTS_PASSED` with the commands run only when every required command passes and the TDD verification has no required seam, coverage, or test-quality failure.
- It appends `TDD_VERIFICATION` before its final test result, then appends `WORKER_FINISHED`, returns the result and every JSON span, and exits.

Invoke Runtime Code Reviewer once with the exact ledger path, offset, limit, `RUN_ID`, `BASE_SHA`, current diff boundary, and complete authoritative and supplementary manifests with read statuses.

- Runtime Code Reviewer examines the implementation diff from `BASE_SHA` against every authoritative-manifest member, using the supplementary manifest only as context. It reports only concrete defects that can prevent build, startup, essential execution, required migration, or completion of a core workflow.
- It looks for subtle app-stopping paths not necessarily exercised by tests, without widening into design, style, maintainability, or non-blocking correctness review.
- It appends `RUNTIME_REVIEWER_FAILED` when at least one qualifying defect exists, otherwise `RUNTIME_REVIEWER_PASSED`.
- It appends `WORKER_FINISHED`, returns every JSON span, and exits.

The orchestrator waits for both agents and validates their spans independently. One agent finishing or failing never cancels, delays, or suppresses the other agent's independent work. Neither agent may emit `REQUEST_PROGRAMMER` or `REQUEST_DATABASE_ENGINEER`; only the orchestrator routes their completed evidence into a repair cycle.

A returned `RESTRICTION_CHANGE_REQUESTED` follows the global Restriction Change Protocol. Resolve it before classifying the requester's result as conclusive. A denial or clarification goes only to the requester. An approval goes only to affected subsequently resumed or launched roles and does not make Test Engineer and Runtime Code Reviewer consume or wait for each other's results. When the requester must answer clarification or continue blocked work after a decision, resume its retained task ID with the original assignment and exact applicable restriction spans. Preserve an unaffected conclusive result when the diff boundary is unchanged.

A returned `REQUEST_HUMAN_ACTION` follows the Human-only Task Handoff and blocks only that agent's result while the other continues. Preserve the unaffected agent's conclusive result without re-invoking it when the diff boundary is unchanged. After resolution, resume the requesting agent's retained task ID with one multi-prompt containing exact original-assignment, request, and resolution spans when that task ID remains usable. The resumed agent reuses its loaded context and completed evidence, runs the newly unblocked and dependent checks, appends updated result evidence and `WORKER_FINISHED`, then returns.

If the requesting verification task ID crashed, was lost, or cannot accept the resolution and the diff boundary is unchanged, retire that unusable ID and launch one fresh same-role replacement inside the current verification batch; do not re-invoke the unaffected role. Append a new `TEST_ENGINEER_ASSIGNED` or `RUNTIME_REVIEWER_ASSIGNED` entry with replacement reason, same batch and diff identifiers, complete authoritative and supplementary manifests, and exact predecessor assignment, request, resolution, and every available result-evidence and `WORKER_FINISHED` span. When a crash prevented a result or `WORKER_FINISHED`, record that signal as `absent-not-produced` with exact crash/unreachability evidence instead of inventing a span. The replacement receives that assignment span, reloads the complete initial role context, appends its own `CONTEXT_LOADED`, validates the unchanged diff, reuses only predecessor evidence it can verify from supplied spans, reruns every newly unblocked, dependent, stale, absent, or otherwise unsafe-to-reuse check, and appends a fresh canonical outcome plus `WORKER_FINISHED`. Retain its returned task ID as the requesting role's active batch ID. If the diff boundary changed, discard both results, retire both task IDs, and start a fresh verification batch against the new diff. Do not complete the parallel verification phase until every required human request is resolved and every requesting or replacement agent has returned a conclusive result.

Validate Test Engineer independently without re-emitting its outcome: `TESTS_PASSED` is conclusive only when required commands pass, every required seam has meaningful evidence, no required coverage or test-quality failure remains, no human or restriction-change request is unresolved, and the result is paired with the latest matching `WORKER_FINISHED` for the same assignment, batch, and diff. `TESTS_FAILED` is conclusive only with exact failure evidence and the matching `WORKER_FINISHED`. A recoverable blocker, pending request, crash, missing result, or unmatched completion remains inconclusive.

Validate Runtime Code Reviewer independently without re-emitting its outcome: `RUNTIME_REVIEWER_PASSED` is conclusive only when no qualifying finding exists, no human or restriction-change request is unresolved, and the result is paired with the latest matching `WORKER_FINISHED` for the same assignment, batch, and diff. `RUNTIME_REVIEWER_FAILED` is conclusive only with qualifying findings and the matching `WORKER_FINISHED`. A recoverable blocker, pending request, crash, missing result, or unmatched completion remains inconclusive.

After both workers have conclusive outcomes for the same assignment spans, verification batch, and diff, append exactly one orchestrator-authored `VERIFICATION_PHASE_COMPLETE`. Set result `passed` only when the canonical outcomes are `TESTS_PASSED` and `RUNTIME_REVIEWER_PASSED`; set result `failed` when either canonical outcome is failed. Include the batch and diff identifiers plus exact spans for both canonical outcomes and both matching `WORKER_FINISHED` entries. Do not append this marker while either worker remains inconclusive, and do not append separate test-complete, runtime-complete, or orchestrator-authored runtime pass/fail signals.

Join the two results only after both are classified for the same diff:

1. If `VERIFICATION_PHASE_COMPLETE` is `passed`, advance to the Parallel Verification Join.
2. If `VERIFICATION_PHASE_COMPLETE` is `failed`, advance once to Diagnose and Repair with every finding from both agents. Test/TDD failures have higher priority: order all Test Engineer repair briefs and evidence before all Runtime Code Reviewer findings. A runtime finding that overlaps a test failure remains represented but uses the test failure as its primary evidence. Do not discard runtime findings because tests failed.
3. If either result remains blocked, unresolved, or otherwise inconclusive, do not append `VERIFICATION_PHASE_COMPLETE`, advance, or infer success from the other result. Apply Phase 3’s one-recovery limit for the same unchanged assignment and boundary; preserve the other role’s valid result and pause if the missing result cannot be recovered.

Retire both verification-batch task IDs immediately after a conclusive join or when abandoning the batch for repair. Never resume them against a changed diff or in a later verification batch.

## Phase 3: Diagnose and Repair

### Run-scoped repair gate

Keep one monotonically increasing repair-cycle counter across test, runtime, final-alignment, and final-review failures. Never reset it by changing phase, reviewer, model, chat, or commit. Before any numbered repair, include the candidate finding set and gate decision in the run ledger. Use stable IDs across rounds: deduplicate by axis, governing requirement or documented rule, affected behavior, and root cause, not wording, line number, or commit hash. Record confirmed fixed, disproven with evidence, still open, or invalidated by a later change. Keep optional improvement suggestions visible but separate from documented violations and specification failures.

- Allow at most **three automatic repair cycles** across all phases in this run before a user checkpoint. One explicit continuation grants **one additional repair cycle**, not a reset or a blanket approval. Count launches, including unsuccessful ones. Existing repair counts and approval evidence survive compaction and handoffs.
- Pause sooner if the same blocker or root cause returns in consecutive verification results without new diagnostic evidence, a proposed fix would undo a previously verified fix, there is no smaller covered repair, or classification/authority cannot be reconciled without a decision. Do not use a new agent or reworded finding to bypass a pause.
- On pause append `REPAIR_PAUSED` with run ID, cycle count, exact open/closed evidence spans, the last verified endpoint, and the smallest next decision or repair. Report checks that still pass and what remains unverified. Wait for an explicit one-cycle continuation, an external prerequisite, or cancellation as applicable; do not queue background work. Record a continuation as `REPAIR_CONTINUE_APPROVED`. This is a resumable pause, not success, cancellation, or permission to waive a requirement.
- This gate also applies to recoverable failures that enter Phase 3 from other phases, not only Phase 7. Do not reinterpret an inconclusive reviewer as a new implementation defect to manufacture a repair. For the same unchanged assignment/boundary, permit one recovery attempt using exact prior evidence; if still inconclusive, record the blocker and pause rather than repeatedly relaunching.

Before each cycle:

1. Read the exact retained `IMPLEMENTATION_RUN_STARTED` span and validate its `RUN_ID`, `BASE_SHA`, initialized manifests, and counter origin before incrementing and recording the repair counter. A missing or mismatched run-start span is `BLOCKED`.
2. Build one complete ordered repair checklist from the failure source:
   - For parallel-verification failure, put every Test Engineer failure, TDD seam gap, red-evidence command, and test repair brief first, followed by every Runtime Code Reviewer finding.
   - For full-code-review failure, include every open confirmed Standards or Spec defect from both axes; preserve its stable ID, axis and severity. Order by `critical`, `high`, `medium`, and `low`. Report optional judgment-only suggestions separately; do not make them mandatory repairs or let them mask a concrete violation at any severity.
3. Give every non-review item a stable finding ID and preserve links between overlapping evidence. A shared root cause may support one correction, but no finding may disappear from the checklist.
4. Append fresh `PROGRAMMER_ASSIGNED` and `DATABASE_ENGINEER_ASSIGNED` cycle entries with the serialized helper for new Programmer and Database Engineer instances. Include the failure source, complete ordered checklist, numbered cycle identifier, complete authoritative and supplementary manifests, every applicable TDD seam ID, red-evidence command, expected/actual behavior, code-review axis and severity, exact authoritative or standards reference, regression-test shape, runtime failure path, affected paths, acceptance evidence, Programmer scope, exact editable migration paths, and mandatory helper path.
5. Require each worker to process applicable checklist items in supplied order. For parallel verification, resolve all applicable test/TDD items before runtime-only items. For full code review, resolve critical before high, high before medium, and medium before low. Both workers must report every assigned finding ID as corrected, conclusively disproven with current evidence, or blocked; partial coverage cannot emit `REPAIR_COMPLETE`.
6. Require Programmer and Database Engineer to invoke the `diagnosing-bugs` skill in Implement context before changing code. Their invocation must pass the exact cycle assignment span and complete applicable ordered checklist, then follow the context's feedback-loop validation, source-specific finding order, internal hypothesis, scoped instrumentation, authority-derived regression seam, fix, verification, cleanup, cross-worker request, and structured-return discipline.
7. Give Programmer one explicit project-relative scope derived from the complete failure set. Use `.` only when the findings cross directories.

Launch fresh Programmer and Database Engineer instances concurrently, retain their task IDs for this repair cycle, and use the complete event-driven request-registry and multi-prompt protocol from Phase 1. Resume only retained agents with concrete unresolved requests until the registry reaches a fixed point. Database Engineer may report `not-applicable` when the failure has no database path. On success, the orchestrator appends `REPAIR_COMPLETE` and `CODING_PHASE_COMPLETE`; on a recoverable blocker it clarifies with another prompt, resolves a prerequisite, or starts the next numbered repair cycle with fresh instances. Only the user may stop the run.

Every successful repair returns to Parallel Test and Runtime Review on the repaired diff and traverses Verification Join, the Final Alignment sizing gate and Final Alignment when not skipped, then Cleanup and Commit. A code-review-triggered repair returns to Phase 7 with the baseline record for scoped verification of its changes. Invoke the run-scoped repair gate again before any further numbered repair.

After an unsuccessful repair, preserve the failure evidence and apply the run-scoped repair gate before launching another cycle.

## Phase 4: Parallel Verification Join

The orchestrator performs this phase without launching another agent. Confirm that the latest `TESTS_PASSED`, `RUNTIME_REVIEWER_PASSED`, both matching `WORKER_FINISHED` entries, and one `VERIFICATION_PHASE_COMPLETE` result `passed` all reference the same assignment spans, current diff, and parallel-verification batch, and that neither agent has an unresolved human request or blocker. A stale, mismatched, missing, failed, or blocked result cannot be combined with the other agent's pass. When the complete join is valid, advance to Orchestrator Final Alignment.

## Phase 5: Orchestrator Final Alignment

The orchestrator performs this phase directly after Test Engineer and Runtime Code Reviewer both passed the latest parallel-verification batch for the same current diff. Do not delegate alignment to Test Engineer, Runtime Code Reviewer, or another subagent. The Counter Selection Protocol's bounded, read-only General discovery task is the sole delegation exception and performs no alignment work. Do not modify implementation while evaluating it.

### Sizing Gate

Run this gate before discarding context or reloading any Phase 5 authority. Its only outcomes are evidenced `FINAL_ALIGNMENT_SKIPPED`, entry into the normal exhaustive alignment below, or a recoverable human/tooling prerequisite. Never state or speculate about an internal context-management failure mode as the reason for this gate.

1. Infer every non-overlapping project-owned code root from current project instructions, manifests, entrypoints, framework and package configuration, worker scopes, migration layout, test layout, scripts, and config-as-code. Include production source, tests, migrations, project scripts, and project-owned config code. Count `docs/.generated/` as a separate required root. Exclude dependencies, vendored code, VCS internals, build and coverage output, caches, temporary directories, and every source area forbidden elsewhere in this workflow. Canonicalize and deduplicate roots and files so nested roots and symlink aliases cannot double-count. Never follow symlinks outside the project. If the complete code-root set is uncertain, append `BLOCKED` with the candidates and ambiguity and ask the user to clarify; do not undercount or substitute the whole project silently.
2. Enumerate regular files across the selected code roots and `docs/.generated/` before invoking a line counter. Record the project-relative roots, exclusion manifest, enumeration command or method, and exact total. If the total is greater than 150, do not invoke a line counter. Append `FINAL_ALIGNMENT_SKIPPED` with skip basis `actual-files`, the exact total, roots, exclusions, enumeration evidence, and the first 151 unique project-relative file paths in bytewise sorted order. That bounded list is the threshold proof. Advance to Phase 6.
3. When the actual total is 150 or fewer, select and run a line counter using the Counter Selection Protocol below. Count all physical lines, defined as blank plus comment plus code lines. Run the same selected tool once across the deduplicated code roots and separately once across `docs/.generated/`; preserve both exact summary outputs. Reconcile each counter's processed-file manifest or count with the earlier enumeration. For every omitted regular file, classify it without reading sensitive content: record binary/non-text omissions separately, and count every omitted text file with a safe non-mutating system line counter such as `wc -l`, preserving exact commands and output and adding one for a nonempty final unterminated line when the counter reports newline characters rather than physical lines. Add the selected counter and supplemental text-file totals; never silently assign zero lines to an unrecognized text file. Compute `virtual_files = floor((code_root_physical_lines + generated_physical_lines) / 2000)` without rounding to nearest. If `virtual_files >= 150`, append `FINAL_ALIGNMENT_SKIPPED` with skip basis `line-derived-files`, actual file count, roots, exclusions, counter executable and version, both exact commands, both exact unedited summary outputs, processed-file reconciliation, omitted binary/non-text paths, supplemental counter commands and exact output, final-line corrections, separate code-root and generated physical-line totals, combined total, divisor, floor operation, and result. Advance to Phase 6.
4. If the line-derived result is below 150, retain the complete sizing evidence for the terminal `FINAL_ALIGNMENT_PASSED` or `FINAL_ALIGNMENT_FAILED` entry and continue with the exhaustive alignment below.

#### Counter Selection Protocol

1. Check executable availability without installing or mutating anything. An installed counter must resolve on `PATH`, return a usable version, pass a harmless capability sample, and expose enough processed/ignored file evidence for reconciliation. If `scc` qualifies, use it. Otherwise, if `tokei` qualifies, use it. If both qualify, use `scc`. For `scc`, use its total physical `Lines`; for `tokei`, use its total `Lines` or the equivalent sum of code, comments, and blanks. Preserve exact version, both commands, both summary outputs, and reconciliation evidence.
2. Only when neither `scc` nor `tokei` is installed, check for `cloc`.
   - If `cloc` is installed, ask one OpenCode question with these fixed choices: `Search for a faster line counter on the system`, `Install a faster line counter`, and `Use cloc`. Put the search choice first as the recommendation. In the question title, add a "type an already installed line counter" option, but do not add it as a choice because OpenCode supplies `Type your own answer` automatically.
   - If `cloc` is not installed, ask one OpenCode question with these fixed choices: `Search for a line counter on the system` and `Install a line counter`. Put the search choice first as the recommendation. Rely on OpenCode's automatic `Type your own answer` field for typing an already-installed executable name.
3. `Use cloc` selects `cloc`; derive physical lines by adding its exact `SUM` blank, comment, and code columns. Never select `cloc` automatically.
4. Treat text entered through `Type your own answer` as an executable name, not as an answer label. Accept only one bare executable token matching `[A-Za-z0-9._+-]+`; reject whitespace, slashes, shell metacharacters, options, or additional arguments. Resolve the token canonically through `PATH` and invoke it only as an argv element without `eval`, command-string interpolation, or a shell expansion. Capture its version, inspect its help or official usage, and prove through a harmless sample plus selected-root summary that it recursively counts the required files, exposes an exact physical-line total or exact blank/comment/code components, and supports processed-file reconciliation. Reject a missing, mutating, ambiguous, sampled, language-incomplete, unsafe, or unparseable tool and ask the applicable question again without claiming a measurement.
5. A search choice launches exactly one fresh one-shot General subagent. Supply detected OS, distribution and version when available, architecture, relevant hardware facts, shell, package managers, current `PATH`, the presence or absence of `cloc`, and the physical-line evidence contract. The General subagent searches current primary web sources for suitable faster counters, then checks those candidates on the system by executable name and standard installation locations. It remains read-only, installs nothing, changes no files, and returns either one installed suitable executable with path, version, capability evidence, and source URLs, or a structured not-found/error result.
   - If it returns a suitable executable, ask the user whether to `Use <name>` or `Return to counter choices`; put use first as the recommendation. Use it only after confirmation and the same capability validation required for custom input.
   - If it returns not-found or error, show the concise result and repeat the applicable original question with its search choice removed. With `cloc`, offer `Use cloc` and `Install a faster one`; without `cloc`, offer only `Install a line counter`. OpenCode's automatic custom-answer field remains available.
6. An install choice is an orchestrator-owned human-only prerequisite. Detect the OS, distribution and version when available, architecture, and available package managers; prefer installing `scc`, then `tokei`, and use another suitable counter only when neither is supported. Append `REQUEST_HUMAN_ACTION` with the selected target, detected system facts, secret classification `none`, blocked sizing work, and safe verification contract, then invoke Wizard in Implement context to produce an OS/system-specific installer. After the user runs it, verify executable path, version, harmless physical-line sample, and reconciliation capability, append `HUMAN_ACTION_RESOLVED`, delete the ephemeral wizard, and restart this Counter Selection Protocol. A failed or unverifiable installation remains unresolved and returns to the applicable counter question.

The search subagent and installation wizard participate only in this sizing gate. They do not read alignment authorities, inspect implementation correctness, write project files, or perform any part of Final Alignment.

Before checking alignment, discard partial-window context and reload every authority and coordination source completely:

1. Read `.temp/subagents.md` from its first line through the current EOF, preserving all run, phase, request, result, and completion entries needed to interpret the active run.
2. Re-enumerate and revalidate the PRD corpus against `PRD-CORPUS.md`, then compare its exact paths to the pinned authoritative manifest. Any added, removed, renamed, missing, reindexed, or structurally invalid member is manifest drift: stop alignment and restart from Phase 0 after the authority change is resolved. If unchanged, reload every authoritative-manifest file from beginning to end, including the complete generated tree and every PRD member; when the entire PRD is absent, confirm no root or detail now exists and reload the exact approved-continuation span.
3. Reload every supplementary-manifest file from beginning to end.
4. Re-read all applicable project instructions, the current implementation diff from `BASE_SHA`, and all current-run TDD, test, and runtime-review evidence.

Do not begin Phase 5 from universal indexes, summaries, selected generated files, a ledger tail, or remembered prior reads. Apply the established authority rules after the complete reload. Build a requirement-level traceability matrix covering every requirement and acceptance condition in every authoritative-manifest member. Also account explicitly for every selected feature directory, every feature `UNIVERSAL.md`, and every dynamic generated feature file; a requirement summary may not hide an uncovered authority or generated file.

For every authoritative requirement, record its exact authority path and location plus the concrete implementation evidence that satisfies it. Evidence may include application source, runtime wiring, migrations, database contracts, tests, integration checks, build/deployment checks, authorization evidence, or an explicit negative guarantee. Record supplementary paths only as contextual evidence, never as the sole source of a required matrix row. Fail alignment when an authoritative requirement exists only in types, fixtures, comments, mocks, unused code, or test-only substitutes without the required production path.

Perform these additional sanity checks:

1. **Application viability:** Detect the application's actual entrypoint and framework. For example, with a React project, verify the entrypoint and `App.tsx` exist, are wired into the production build, and render a coherent working page rather than `null`, an empty document, a fatal error, or a broken placeholder. Run or inspect runtime smoke evidence sufficient to establish that the page mounts.
2. **Feature inclusion:** Verify every generated feature slice is represented in the effective coded project and connected to the appropriate runtime, database, build, or verification boundary. Detect isolated contracts that no production or verification path consumes.
3. **Test alignment:** Verify tests reference project files and APIs that exist, exercise current production behavior rather than stale or removed contracts, and do not manufacture success entirely through mocks or test-only implementations. Correlate application, integration, and database assertions so they describe the same contracts.
4. **Database API availability:** When the project has database infrastructure, inventory every database API or RPC referenced by application code and tests. Verify each exists in the effective migrations/schema, has the expected authentication and grants, and has real integration or database evidence. Detect stale names, missing migrations, anonymous-access mismatches, and unrestricted browser table operations. Record `not-applicable` only when no database exists.
5. **Operational sanity:** Verify required build, private deployment, authorization, storage-deletion, provider-disablement, and other cross-feature evidence is present and corresponds to the current code rather than an earlier diff or phase.

The orchestrator may run targeted read-only or verification commands needed to resolve uncertainty. Follow project-native tooling, preserve unrelated changes, do not weaken requirements, and leave any local service it starts in the project-required final state.

If Final Alignment discovers a genuine human-only prerequisite, the orchestrator follows the Human-only Task Handoff directly, then reloads the complete Phase 5 context and resumes the exhaustive check. Do not classify a human-only prerequisite as a passed, failed, or silently skipped check before the wizard request is resolved.

Final Alignment is an exhaustive check, not fail-fast. A failed matrix row, command, app check, test-alignment check, database check, or operational check must be recorded, but it must not stop remaining checks. Complete the entire generated-file matrix and every planned sanity check, preserving independent failure evidence for each. When one failure prevents a dependent check from executing, record that dependent check as `blocked-by:<finding-id>` with the prerequisite evidence rather than silently skipping it. Report all failed and blocked checks together.

If every authoritative requirement and generated file maps to sufficient current evidence and all sanity checks pass, append `FINAL_ALIGNMENT_PASSED` with the serialized helper. Include complete sizing-gate evidence, authoritative and supplementary manifest statuses, the complete matrix or an unambiguous linked ledger summary, commands run, database applicability, app-page evidence, and residual environment limitations. Advance to Phase 6.

If any check fails, append `FINAL_ALIGNMENT_FAILED` with complete sizing-gate evidence, the complete set of failed and blocked checks, stable finding IDs, exact authority and generated paths, project paths, missing or contradictory evidence, commands, and required adjustments. Enter Phase 3, which alone increments the shared repair-cycle number, and place every alignment finding into the fresh Programmer and Database Engineer repair assignments. The repair cycle must maintain a finding-resolution checklist and may emit `REPAIR_COMPLETE` only after every recorded finding is resolved with current code and evidence; partial repair cannot advance to Parallel Verification. After all findings are resolved, rerun Parallel Test and Runtime Review, then the Final Alignment sizing gate and Final Alignment when not skipped. Do not proceed on partial coverage.

## Phase 6: Cleanup and Commit

The orchestrator performs cleanup directly without delegating:

1. Confirm this run has canonical `TESTS_PASSED` and `RUNTIME_REVIEWER_PASSED` outcomes plus `VERIFICATION_PHASE_COMPLETE` result `passed` from the same latest parallel-verification batch after the most recent repair, followed by either `FINAL_ALIGNMENT_PASSED` or a fully evidenced `FINAL_ALIGNMENT_SKIPPED` for that current implementation.
2. Inspect `git status`, `git diff`, and recent commits. Build the commit file list from this run's worker results and exclude unrelated pre-existing or concurrent changes.
3. Delete resolved ephemeral wizard scripts unless the user requested a repeatable checked-in wizard. Then confirm no unresolved human-action request or ephemeral wizard remains. Preserve `.temp/subagents.md` and `.temp/` so this run and its `RUN_ID` remain available to future Implement sessions.
4. If the run's changes cannot be isolated safely, ask the user rather than committing unrelated work. Otherwise stage only the run's files and commit them with a concise repository-style message. Never amend, bypass hooks, or create an empty commit.
5. After the commit succeeds, append `IMPLEMENTATION_COMMITTED` to `.temp/subagents.md` and capture its span. Include `RUN_ID`, `BASE_SHA`, `IMPLEMENTATION_SHA`, authoritative and supplementary manifest statuses, changed files, repair-cycle count, verification results, final-alignment pass evidence or skip basis and proof, approved limitations, and the transition to Phase 7.

Never delete, truncate, replace, archive, or reset `.temp/subagents.md` during cleanup or when a future Implement run begins. Every future run appends to the same ledger under a new `RUN_ID`; run-scoped inspection and coordination distinguish its signals from retained history. Record the resulting `IMPLEMENTATION_SHA` in both the retained final summary and active session context.

## Phase 7: Code Review and Repair Verification

Validate the current run's `IMPLEMENTATION_COMMITTED` span and candidate `IMPLEMENTATION_SHA`. Invoke `code-review` in Implement Phase 7 mode with the immutable `BASE_SHA`, candidate endpoint, run ID, complete authoritative and supplementary manifests and read statuses, repository standards, forbidden `docs/features/` and `docs/increments/` contents, and every applicable unexpired restriction approval with its provenance, or `none`. Increment the Phase 7 invocation count and append `CODE_REVIEW_STARTED` with the reviewed endpoint and mode.

- **Initial baseline:** Review both axes across the complete committed range. Persist separate, stable-ID findings and compact coverage records by review unit in the run ledger as units complete. Record each unit’s authority, diff paths, evidence dependencies, and endpoint. Preserve findings even when another unit is incomplete. An incomplete baseline must be completed at the same endpoint or paused; it is not successful review.
- **After repair:** Supply the last fully covered endpoint, exact open finding IDs and evidence, the repair delta to current HEAD, and the prior unit records. Recheck every open finding and changed or affected behavior, including repairs to tests and shared dependencies. Reuse unaffected coverage only when supported by unchanged authorities, reviewed paths and evidence dependencies. Uncertain carry-forward invalidates the unit; re-review only affected units. Do not automatically restart the whole baseline. If the scope cannot be bounded, pause with the coverage gap and ask whether to authorize a new full baseline.
- **Reconcile:** Keep the two axes distinct; reuse stable IDs for repeated defects, and record both a cited requirement/rule and concrete evidence for new confirmed defects. A newly found defect counts when the repair introduced it, invalidated earlier coverage, or it is a clearly evidenced release blocker in the original scope. No unrelated cleanup, speculative smells, or new acceptance criteria. Report other new observations as follow-ups, not an expanding repair brief. A known unresolved confirmed defect is never marked passed just because it was not a permitted automatic repair.
- **Advance or pause:** If both axes have valid coverage at the candidate endpoint, all prior confirmed defects are resolved, and no new confirmed defect blocks the result, append `CODE_REVIEW_PASSED` and `CODE_REVIEW_PHASE_COMPLETE` with coverage and endpoint. Otherwise record `CODE_REVIEW_FAILED` for proven defects, or `BLOCKED` for inconclusive coverage with its exact evidence. A repair must pass Phase 3's run-scoped gate. Optional suggestions are reported separately. If an out-of-delta confirmed defect needs a decision, or review coverage stays inconclusive after the bounded recovery, append `REPAIR_PAUSED` and wait rather than starting a fresh full review.

All subsequent repairs still traverse Phase 3, Parallel Test and Runtime Review, Verification Join, the Final Alignment sizing gate, Cleanup and Commit, and this phase. Never reuse stale test/alignment outcomes, waive confirmed defects, amend a prior commit, or create a new run ID just to reset counters. On explicit cancellation, preserve evidence and record `CODE_REVIEW_STOPPED` when this is the active phase.

## Final Report

Report:

- implemented generated increment and feature directories;
- PRD root status, exact detail-member paths and statuses, or the user's approved complete-PRD-absence continuation;
- authoritative-manifest paths, statuses, conflicts, and requirement coverage;
- supplementary-manifest paths, statuses, and context coverage;
- implementation and repair-cycle counts;
- Phase 7 invocation count, baseline/recheck scope, and any repair pause or bounded continuation;
- authoritative test commands and status;
- runtime review status;
- orchestrator final-alignment pass status and generated-file coverage summary, or skip basis with complete actual-file or line-derived proof;
- implementation commit SHA;
- full code-review Standards findings;
- full code-review Spec findings;
- any residual risks, skipped checks, or environment limits.

Do not claim success unless the generated tree validated, both agents passed the latest parallel-verification batch for the same diff, orchestrator final alignment either passed for every generated file and sanity check or emitted a fully evidenced `FINAL_ALIGNMENT_SKIPPED` for that diff, cleanup was safe, the latest implementation commit succeeded, and the latest Phase 7 invocation appended `CODE_REVIEW_PASSED` with no unresolved confirmed defect at any severity. Report optional suggestions separately; missing or invalidated evidence is never a pass.
