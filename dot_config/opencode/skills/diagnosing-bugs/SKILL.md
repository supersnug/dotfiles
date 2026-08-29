---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions, with scoped Implement and Update contexts for repair invocations. Use when the user says "diagnose"/"debug this", reports something broken/throwing/failing/slow, or an implementation workflow assigns diagnosis before repair.
---

# Diagnosing Bugs

A discipline for hard bugs. Skip phases only when explicitly justified.

When exploring the codebase, read `CONTEXT.md` (if it exists) to get a clear mental model of the relevant modules, and check ADRs in the area you're touching.

## Determine Context

Use **Implement context** only when the active `implement` orchestrator, Programmer, or Database Engineer explicitly invokes Diagnosing Bugs for an exact current-run assignment. The presence of `.temp/subagents.md`, implementation signals, `docs/.generated/`, failing tests, an implementation branch, or another implementation artifact does not activate this context by itself.

Test Engineer, Runtime Code Reviewer, and code-review subagents may not invoke Diagnosing Bugs during Implement. If one does, return `invalid-implement-caller` and do not fall back to general context.

Use **Update context** only when the active `update` orchestrator explicitly invokes Diagnosing Bugs for a current repair pass. Update review agents may not invoke it. The presence of update commits, failed checks, review findings, or an update branch does not activate this context by itself.

Every other invocation uses **general context** and follows the six phases below without the Implement overrides.

## Implement Context

The invoking caller must provide:

- `RUN_ID`, current phase, and coding-cycle identifier (`initial` or repair-cycle number);
- caller role and exact worker-assignment or orchestrator failure-evidence ledger spans;
- the complete ordered finding checklist applicable to the caller, with stable IDs;
- supplied red evidence and commands, or an explicit statement that none exists, plus expected and actual behavior, authority references, and acceptance conditions;
- the caller's exact editable scope or migration allowlist;
- complete authoritative and supplementary manifests with per-path read statuses;
- project validation commands and any known human-action or environment blockers.

If a required input is missing, return `invalid-implement-invocation` with the missing field names. Do not fall back to general context or diagnose guessed scope.

Preserve Implement authority and ownership boundaries. Never read, search, quote, summarize, or inspect contents under `docs/features/` or `docs/increments/`. Read `docs/prd/` members only through the supplied complete authoritative manifest and never rediscover them. Treat every present authoritative-manifest member as co-authoritative and report material conflicts rather than choosing a winner. Treat every supplementary-manifest member as equal non-authoritative context that cannot create, widen, or override requirements. Do not edit outside the caller's scope, weaken acceptance evidence, modify generated documents, choose a workflow transition, write the coordination ledger, invoke another skill, launch a subagent, contact the user directly, or perform work owned by another role.

Apply all six phases below with these Implement-specific rules:

1. **Build or validate the feedback loop.** Start from the supplied test/TDD red evidence and commands. Run the narrowest supplied command at least once and verify that it is current, red-capable for the exact finding, deterministic enough to diagnose, agent-runnable, and permitted for the caller. Reuse a valid loop instead of rebuilding it. Build a new loop only when supplied evidence is stale, non-specific, non-reproducible, or absent, and keep the new loop inside caller scope.
2. **Reproduce and minimise in checklist order.** Preserve the orchestrator's supplied order: test/TDD findings before runtime-only findings for parallel-verification repair, or `critical`, `high`, `medium`, then `low` for code-review repair. Preserve every finding ID and original review axis. A shared root cause may support one correction, but no overlapping finding may disappear. Minimise only as far as needed to distinguish the assigned failure without changing authority-defined behavior.
3. **Hypothesise without a user checkpoint.** Generate and test the required ranked, falsifiable hypotheses internally. Do not show them to or wait for the user. If unresolved product intent prevents diagnosis, return a structured ambiguity to the orchestrator; only the orchestrator may invoke Implement-context Grilling.
4. **Instrument safely.** Map every probe to one hypothesis, change one variable at a time, tag temporary instrumentation, and keep every write within caller scope. Database Engineer must not create application or test instrumentation; Programmer must not run database commands or edit migration-owned paths.
5. **Fix at the authority-derived seam.** Add a regression test only when an assigned authoritative-manifest contract or existing public interface supplies the correct seam. Do not invent a seam or derive one solely from supplementary content. If the needed test, migration, or implementation change belongs to the other worker, return a structured `REQUEST_PROGRAMMER` or `REQUEST_DATABASE_ENGINEER` brief for the caller to append. Apply the smallest fix and verify both the minimised and original red evidence.
6. **Clean up and report.** Remove all tagged instrumentation and throwaway artifacts within scope, rerun the applicable targeted checks, and include the confirmed root cause for the orchestrator's eventual commit summary. Do not invoke or recommend `improve-codebase-architecture` during Implement. Record an absent correct seam as a repair or final-alignment constraint rather than starting another workflow.

When human-only access, credentials, approval, dashboard interaction, physical action, or unavailable artifacts block a phase, return a structured human-action brief to the caller. The caller appends `REQUEST_HUMAN_ACTION`; this skill never invokes Wizard or asks the user directly.

Return a structured Implement diagnosis containing both manifest statuses, each finding ID and exact authoritative provenance, supplementary context consulted, feedback-loop command and observed red evidence, minimised reproduction, ranked hypotheses and falsification evidence, confirmed root cause, changed or recommended paths, regression-test disposition, targeted verification results, cleanup evidence, cross-worker requests, human-action needs, and unresolved blockers. The invoking caller owns ledger entries and implementation reporting.

## Update Context

The invoking Update orchestrator must provide:

- the current phase and repair-pass number;
- the complete ordered finding checklist with stable IDs, original check, and severity when applicable;
- red evidence and commands, or an explicit statement that none exists, plus expected and actual behavior;
- the user's authoritative invocation text and current acceptance conditions;
- every exact selected or root-expanded documentation path and its role;
- the editable project scope;
- project validation commands; and
- known human-action or environment blockers.

If a required input is missing, return `invalid-update-invocation` with the missing field names. Do not fall back to general or Implement context or diagnose guessed scope.

Preserve Update authority and orchestration boundaries. Under `docs/`, read applicable `docs/agents/` instructions and only the exact `docs/product-specification.md`, `docs/prd/...`, `docs/features/...`, `docs/research/...`, or other documentation paths supplied by the orchestrator's immutable selection manifest. The orchestrator has already expanded a selected PRD root; never enumerate documentation directories, discover adjacent files, or follow documentation links yourself. Treat the invocation text as authoritative and selected docs as supplementary; report a material conflict instead of choosing a winner. Do not edit outside the supplied scope, weaken acceptance conditions, choose a workflow transition, invoke another skill, launch a subagent, contact the user directly, or commit.

Apply all six phases below with these Update-specific rules:

1. **Build or validate the feedback loop.** Start from supplied failure evidence and run the narrowest objective signal that can detect the finding. Reuse a valid signal. For a standards, scope, coverage, or other non-runtime finding that cannot have a red-capable runtime loop, explicitly justify why the normal loop is inapplicable and establish the narrowest deterministic inspection or validation signal instead.
2. **Reproduce and minimise in checklist order.** Process Test Runner findings first, then all remaining findings from critical to low while preserving every ID and original check. A shared root cause may support one correction, but no finding may disappear.
3. **Hypothesise without a user checkpoint.** Generate and test ranked, falsifiable hypotheses internally. Return unresolved product intent to the Update orchestrator for Update-context Grilling.
4. **Instrument safely.** Map each probe to a hypothesis, change one variable at a time, tag temporary instrumentation, and keep every write inside the supplied scope.
5. **Fix at the accepted seam.** Add a regression test only when the invocation, a selected source, or an existing public interface supplies the correct seam. Apply the smallest fix and verify both the minimised and original evidence.
6. **Clean up and report.** Remove instrumentation and throwaway artifacts, rerun targeted checks, and include the confirmed root cause for the next non-amended repair commit.

When human-only access or unavailable evidence blocks diagnosis, return a structured human-action brief to the Update orchestrator. Return a structured Update diagnosis containing each finding ID and provenance, selected docs consulted, feedback signal and evidence, minimised reproduction or justified non-runtime signal, hypotheses and falsification evidence, confirmed root cause, changed or recommended paths, regression-test disposition, targeted verification, cleanup evidence, human-action needs, and unresolved blockers.

## Redact

This skill has you show commands, outputs and captured artifacts. **Redact every secret first** — write `<REDACTED>` in its place. Build loops against env vars, so the credential stays in the environment rather than in what you show. Captured artifacts carry auth headers: quote only the lines that carry the signal.

If the redacted output is not enough to diagnose the bug, say so and ask the user.

## Phase 1 — Build a feedback loop

**This is the skill.** Everything else is mechanical. If you have a **tight** pass/fail signal for the bug — one that goes red on _this_ bug — you will find the cause; bisection, hypothesis-testing, and instrumentation all just consume it. If you don't have one, no amount of staring at code will save you.

Spend disproportionate effort here. **Be aggressive. Be creative. Refuse to give up.**

### Ways to construct one — try them in roughly this order

1. **Failing test** at whatever seam reaches the bug — unit, integration, e2e.
2. **Curl / HTTP script** against a running dev server.
3. **CLI invocation** with a fixture input, diffing stdout against a known-good snapshot.
4. **Headless browser script** (Playwright / Puppeteer) — drives the UI, asserts on DOM/console/network.
5. **Replay a captured trace.** Save a real network request / payload / event log to disk; replay it through the code path in isolation.
6. **Throwaway harness.** Spin up a minimal subset of the system (one service, mocked deps) that exercises the bug code path with a single function call.
7. **Property / fuzz loop.** If the bug is "sometimes wrong output", run 1000 random inputs and look for the failure mode.
8. **Bisection harness.** If the bug appeared between two known states (commit, dataset, version), automate "boot at state X, check, repeat" so you can `git bisect run` it.
9. **Differential loop.** Run the same input through old-version vs new-version (or two configs) and diff outputs.
10. **HITL bash script.** Last resort. If a human must click, drive _them_ with `scripts/hitl-loop.template.sh` so the loop is still structured. Captured output feeds back to you.

Build the right feedback loop, and the bug is 90% fixed.

### Tighten the loop

Treat the loop as a product. Once you have _a_ loop, **tighten** it:

- Can I make it faster? (Cache setup, skip unrelated init, narrow the test scope.)
- Can I make the signal sharper? (Assert on the specific symptom, not "didn't crash".)
- Can I make it more deterministic? (Pin time, seed RNG, isolate filesystem, freeze network.)

A 30-second flaky loop is barely better than no loop; a 2-second deterministic one is tight — a debugging superpower.

### Non-deterministic bugs

The goal is not a clean repro but a **higher reproduction rate**. Loop the trigger 100×, parallelise, add stress, narrow timing windows, inject sleeps. A 50%-flake bug is debuggable; 1% is not — keep raising the rate until it's debuggable.

### When you genuinely cannot build a loop

Stop and say so explicitly. List what you tried. Ask the user for: (a) access to whatever environment reproduces it, (b) a redacted captured artifact (HAR file, log dump, core dump, screen recording with timestamps), or (c) permission to add temporary production instrumentation. Do **not** proceed to hypothesise without a loop.

### Completion criterion — a tight loop that goes red

Phase 1 is done when the loop is **tight** and **red-capable**: you can name **one command** — a script path, a test invocation, a curl — that you have **already run at least once** (show the invocation and its output, redacted), and that is:

- [ ] **Red-capable** — it drives the actual bug code path and asserts the **user's exact symptom**, so it can go red on this bug and green once fixed. Not "runs without erroring" — it must be able to _catch this specific bug_.
- [ ] **Deterministic** — same verdict every run (flaky bugs: a pinned, high reproduction rate, per above).
- [ ] **Fast** — seconds, not minutes.
- [ ] **Agent-runnable** — you can run it unattended; a human in the loop only via `scripts/hitl-loop.template.sh`.

If you catch yourself reading code to build a theory before this command exists, **stop — jumping straight to a hypothesis is the exact failure this skill prevents.** No red-capable command, no Phase 2.

## Phase 2 — Reproduce + minimise

Run the loop. Watch it go red — the bug appears.

Confirm:

- [ ] The loop produces the failure mode the **user** described — not a different failure that happens to be nearby. Wrong bug = wrong fix.
- [ ] The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- [ ] You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

### Minimise

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut — keep only what's load-bearing for the failure.

Why bother: a minimal repro shrinks the hypothesis space in Phase 3 (fewer moving parts left to suspect) and becomes the clean regression test in Phase 5.

Done when **every remaining element is load-bearing** — removing any one of them makes the loop go green.

Do not proceed until you have reproduced **and** minimised.

## Phase 3 — Hypothesise

Generate **3–5 ranked hypotheses** before testing any of them. Single-hypothesis generation anchors on the first plausible idea.

Each hypothesis must be **falsifiable**: state the prediction it makes.

> Format: "If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse."

If you cannot state the prediction, the hypothesis is a vibe — discard or sharpen it.

**Show the ranked list to the user before testing.** They often have domain knowledge that re-ranks instantly ("we just deployed a change to #3"), or know hypotheses they've already ruled out. Cheap checkpoint, big time saver. Don't block on it — proceed with your ranking if the user is AFK.

## Phase 4 — Instrument

Each probe must map to a specific prediction from Phase 3. **Change one variable at a time.**

Tool preference:

1. **Debugger / REPL inspection** if the env supports it. One breakpoint beats ten logs.
2. **Targeted logs** at the boundaries that distinguish hypotheses.
3. Never "log everything and grep".

**Tag every debug log** with a unique prefix, e.g. `[DEBUG-a4f2]`. Cleanup at the end becomes a single grep. Untagged logs survive; tagged logs die.

**Perf branch.** For performance regressions, logs are usually wrong. Instead: establish a baseline measurement (timing harness, `performance.now()`, profiler, query plan), then bisect. Measure first, fix second.

## Phase 5 — Fix + regression test

Write the regression test **before the fix** — but only if there is a **correct seam** for it.

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

**If no correct seam exists, that itself is the finding.** Note it. The codebase architecture is preventing the bug from being locked down. Flag this for the next phase.

If a correct seam exists:

1. Turn the minimised repro into a failing test at that seam.
2. Watch it fail.
3. Apply the fix.
4. Watch it pass.
5. Re-run the Phase 1 feedback loop against the original (un-minimised) scenario.

## Phase 6 — Cleanup + post-mortem

Required before declaring done:

- [ ] Original repro no longer reproduces (re-run the Phase 1 loop)
- [ ] Regression test passes (or absence of seam is documented)
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` the prefix)
- [ ] Throwaway prototypes deleted (or moved to a clearly-marked debug location)
- [ ] The hypothesis that turned out correct is stated in the commit / PR message — so the next debugger learns

**Then ask: what would have prevented this bug?** If the answer involves architectural change (no good test seam, tangled callers, hidden coupling) hand off to the `/improve-codebase-architecture` skill with the specifics. Make the recommendation **after** the fix is in, not before — you have more information now than when you started.
