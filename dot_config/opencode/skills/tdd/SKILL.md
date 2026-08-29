---
name: tdd
description: Test-driven development plus read-only Test Engineer and Update Test Runner seam verification. Use for test-first features, red-green work, integration tests, or when an implementation workflow audits test evidence and produces repair briefs.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. In general context it drives the loop directly. In Test Engineer context it audits the implementation's seams and test evidence read-only, then returns red evidence and repair briefs to the caller.

When exploring the codebase, read `CONTEXT.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## Determine Context

Use **Test Engineer context** only when the Test Engineer explicitly invokes TDD while handling an exact orchestrator assignment from the active `implement` workflow. The presence of tests, `.temp/subagents.md`, `docs/.generated/`, implementation signals, or an implementation branch does not activate this context by itself.

Use **Test Runner context** only when the Test Runner explicitly invokes TDD while handling a Phase 4 assignment from the active `update` workflow. The presence of tests, update commits, review findings, selected documentation, or an update branch does not activate this context by itself.

Every other invocation uses **general context** and follows the normal red → green workflow.

## Test Engineer Context

The invoking Test Engineer must provide:

- `RUN_ID` and exact Test Engineer assignment ledger span;
- `BASE_SHA` and current implementation diff boundary;
- complete authoritative manifest with every PRD corpus member's per-path read status and approved complete-PRD-absence evidence when applicable;
- complete supplementary manifest with per-path read status;
- project-required validation commands.

If Test Engineer context was explicitly invoked but a required input is missing, return `invalid-test-engineer-invocation` with the missing field names. Do not fall back to general context.

Remain read-only. Do not create or edit tests, production code, snapshots, fixtures, configuration, or generated files. Do not invoke `codebase-design`, `code-review`, or another skill. The Test Engineer owns evidence collection; Programmer and Database Engineer own test and implementation changes in a later repair cycle.

Treat observable seams stated by any authoritative-manifest member and existing public interfaces as pre-agreed for this workflow. Do not ask the user to reconfirm those seams. Supplementary content may clarify a seam but cannot establish one by itself. If a required seam cannot be identified without inventing an interface or contradicting an authority, report a seam blocker rather than guessing.

Before broad verification:

1. Build stable seam IDs and map every relevant changed or authoritative requirement to its exact authority path and location, public interface, test layer, existing test path, expected evidence, and implementation owner.
2. Audit existing tests for public behavior, independent expected values, sensitivity to production changes, stale paths/APIs, excessive mocking, test-only implementations, and missing authoritative-requirement coverage.
3. Run targeted commands for changed seams, then the complete project-required validation sequence.
4. Capture every failure as red evidence: exact command, seam ID, expected behavior, actual behavior, exact authoritative provenance, supplementary context consulted, responsible repair agent, and required regression-test shape.
5. Treat required missing or ineffective coverage as a test failure even when the existing suite is green.
6. Complete the seam and quality audit even when one finding fails. When a prerequisite makes a command meaningless, record it as blocked by the finding rather than silently skipping it.

Return a structured TDD verification containing both manifest statuses, the authority-provenance seam matrix, supplementary context consulted, coverage gaps, test-quality findings, targeted and full command evidence, repair briefs, and seam blockers. The Test Engineer records that result as `TDD_VERIFICATION` through the implementation ledger helper; this skill does not write the ledger itself.

`TESTS_PASSED` is justified only when project commands pass, every required seam has meaningful evidence, no required TDD coverage gap remains, and no required human-action request is unresolved.

## Test Runner Context

The invoking Test Runner must provide:

- `BASE_SHA` and current committed `HEAD`;
- the user's authoritative invocation text and observable acceptance conditions;
- every exact selected or root-expanded documentation path, content, and supplementary role;
- the Update documentation boundary; and
- project-required validation commands.

If Test Runner context was explicitly invoked but a required input is missing, return `invalid-test-runner-invocation` with the missing field names. Do not fall back to general or Test Engineer context.

Remain read-only. Do not create or edit tests, production code, snapshots, fixtures, configuration, generated files, or a coordination ledger. Do not invoke another skill, launch a subagent, or ask the user questions. Under `docs/`, read applicable `docs/agents/` instructions and only the exact `docs/product-specification.md`, `docs/prd/...`, `docs/features/...`, `docs/research/...`, or other documentation paths supplied by the caller's immutable selection manifest. The Update orchestrator has already expanded a selected PRD root; do not enumerate documentation directories, discover adjacent files, or follow documentation links yourself. Treat the invocation text as authoritative and selected docs as supplementary; report a material conflict instead of choosing a winner.

Before broad verification:

1. Build stable seam IDs mapping every changed or requested behavior to its invocation requirement, selected context, public interface, test layer, existing test path, and expected evidence.
2. Audit tests for public behavior, independent expected values, sensitivity to the changed production behavior, stale paths or APIs, excessive mocking, test-only substitutes, and missing requested coverage.
3. Run targeted commands for changed seams, then the complete project-required validation sequence.
4. Capture every failure with the exact command, seam ID, expected and actual behavior, requirement provenance, and required regression-test shape.
5. Treat required missing or ineffective coverage as a failure even when existing commands pass.
6. Complete independent seam and quality checks when safe; mark dependent checks blocked rather than silently skipping them.

Return a structured Test Runner verification containing the reviewed range, selected-source statuses, seam matrix, coverage gaps, test-quality findings, targeted and full command evidence, repair briefs, blockers, and whether a Test Runner `PASS` is justified. This skill does not write files or emit workflow signals.

## General Context

Use the shared test principles below and perform the normal red → green loop. General context may write tests and minimal implementation as requested by its caller; Test Engineer context may not.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification — "user can checkout with valid cart" tells you exactly what capability exists — and survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams — where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** In general context, before writing any test, write down the seams under test and confirm them with the user. No test is written at an unconfirmed seam. In Test Engineer context, use the authority-derived seams defined above and report ambiguity instead of asking again. You can't test everything — agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?"

When the shape of that interface is itself in question in general context, use the `/codebase-design` vocabulary as a reference when available. In Test Engineer context, do not invoke another skill; record the seam ambiguity for orchestrator action.

## Anti-patterns

- **Implementation-coupled** — mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological** — the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth — a known-good literal, a worked example, the spec.
- **Horizontal slicing** — writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead — one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## General-Context Rules of the Loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.
