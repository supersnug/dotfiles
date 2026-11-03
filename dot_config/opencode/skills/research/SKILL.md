---
name: research
description: Investigate scoped questions against high-trust primary sources and capture verifiable findings as Markdown. Run one ready task in the main session; fan out only multiple independent tasks to dedicated Research workers.
---

# Research

Answer research questions with evidence another agent can verify. Research is not inherently background work and does not automatically delegate. One ready task runs in the main session. Two or more independent ready tasks run concurrently in dedicated Research subagents, each handling exactly one task through this skill.

OpenCode V2 supports foreground and background child sessions through the `subagent` tool. Use `background: true` when the caller has independent work to continue; retain each returned `sessionID` and consume its completion notification without polling. Otherwise launch foreground subagent calls concurrently and aggregate their returned results. A background launch acknowledgement is not a completed research result; never start dependent work or declare the batch complete before every required result arrives.

## Determine Context

Use **Research worker context** only when the dedicated Research subagent explicitly invokes this skill for one exact assignment. A worker executes that task directly and must never split, delegate, or invoke another Research worker.

Use **Wayfinder context** only when Wayfinder explicitly invokes Research for one or more `wayfinder:research` issues. The presence of `docs/research/`, research branches, or Wayfinder files does not activate this context by itself.

Every other invocation uses **general context**.

## Identify Research Tasks

Before investigating, turn the request into a small dependency graph of research tasks.

A research task has:

- one independently answerable question;
- a clear reason the answer matters;
- evidence that would count as an answer;
- known caller constraints;
- one unique output artifact; and
- any prerequisite research tasks.

Do not split one coherent question merely to manufacture parallelism. Split when questions can be answered and documented independently, such as separate providers, unrelated repository subsystems, or distinct external contracts. Keep dependent work in later rounds.

## Execute Dependency Rounds

For each round, identify all ready tasks whose prerequisites are satisfied:

- **One ready task:** execute it directly in the main session.
- **Two or more independent ready tasks:** assign unique artifact paths and any required branch/worktree details, then launch one dedicated Research subagent per task concurrently in a single parallel tool call.
- **Worker context:** execute the one assigned task directly regardless of any adjacent questions discovered. Return newly discovered follow-up questions to the caller instead of delegating.

After a parallel batch returns, validate and aggregate its results. Then recompute the ready set. A later round with one task returns to main-session execution; a later round with multiple independent tasks fans out again.

Each worker prompt must include:

- the exact research question and completion evidence;
- relevant caller context and constraints;
- prerequisite conclusions it may rely on;
- the assigned output path;
- Wayfinder branch and worktree details when applicable;
- the required return fields; and
- an instruction to invoke `/research` in Research worker context before investigating.

Do not paste research methodology into the prompt. The worker loads it from this skill. Never use a General subagent when the dedicated Research agent is available.

## Select Research Shapes

Read every guide that applies to the task:

- [REPOSITORY.md](./REPOSITORY.md) for current repository behavior, structure, tests, configuration, data, or history.
- [EXTERNAL.md](./EXTERNAL.md) for official documentation, standards, upstream source, first-party APIs, release notes, pricing, policies, or legal terms.
- [COMPARISON.md](./COMPARISON.md) when comparing providers, libraries, platforms, or approaches against shared criteria.

A task may combine shapes. For example, verifying whether a provider fits the current application requires both repository and external research; comparing several providers also requires the comparison guide.

## Shared Process

For each task:

1. **State the question.** Make the scope and completion evidence explicit before searching.
2. **Load existing context.** Read caller-provided material and relevant existing research so the work does not repeat settled facts.
3. **Plan sources.** Identify who owns each needed fact and prefer that source directly.
4. **Investigate.** Read, query, or run focused checks until the evidence answers the question or establishes that a material fact is unavailable.
5. **Track claims.** Keep citations adjacent to the claims they support. Record conflicts, uncertainty, versions, dates, plans, jurisdictions, and environment assumptions where material.
6. **Synthesize.** Answer the question directly. Distinguish verified facts, reasoned conclusions, caller decisions, and unresolved unknowns.
7. **Write the artifact.** Produce one Markdown file at the assigned or convention-derived path.
8. **Verify.** Reopen the artifact, check every material claim against its cited source, ensure links and repository references resolve, and confirm the conclusion does not exceed the evidence.
9. **Return.** Report the direct answer, artifact path, limitations, unresolved questions, and caller-specific handoff fields.

Stop when the question is answered at the confidence the caller needs. Do not collect sources merely to make the document look comprehensive.

## Evidence Rules

- Prefer primary sources: current source code, executable tests, official documentation, standards, upstream repositories, first-party APIs, release notes, pricing pages, and governing policies or terms.
- Use secondary sources to discover primary evidence or to provide clearly labelled context, not as authority for a claim the owner documents.
- Cite material claims near the relevant text rather than attaching an unconnected bibliography.
- Record retrieval dates for mutable web facts and exact versions or commits when behavior varies by release.
- If authoritative sources conflict, present the conflict and its consequences. Do not silently choose the convenient source.
- If a fact is undocumented, inaccessible, plan-dependent, or impossible to verify, say so. Do not turn absence of evidence into a positive claim.
- Treat existing research as context, not automatic authority. Follow its citations before relying on a material claim.

## Artifact Contract

Research documents have no prescribed heading structure. Use the shape that communicates the answer clearly, but every artifact must contain:

- the scoped research question;
- a direct answer or conclusion;
- material findings with nearby citations;
- conflicting evidence, uncertainty, and unresolved facts;
- relevant version, date, plan, jurisdiction, or environment boundaries; and
- enough source detail for another agent to verify the work.

One task produces one artifact. Parallel workers never edit the same file.

## General Context

In general context:

- follow the repository's existing research-note location and naming convention;
- use the active branch unless the caller explicitly requires isolation;
- if no convention exists, choose a sensible Markdown location and report it;
- assign unique artifact paths before parallel dispatch;
- do not create a commit unless the caller requests one; and
- aggregate all task answers, limitations, and artifact paths in the main session.

Do not assume `docs/research/`, a PRD, an issue tracker, or Wayfinder exists.

## Wayfinder Context

Before planning execution, load:

- the complete validated PRD corpus defined by [`PRD-CORPUS.md`](../brainstorming/PRD-CORPUS.md);
- the actual Wayfinder map;
- every selected research issue;
- directly relevant feature, increment, domain, and prior research documents; and
- prerequisite issue resolutions.

Wayfinder research tasks always use isolated branches and artifacts:

1. Assign each issue a unique descriptive `research/<name>` branch.
2. Assign a separate worktree outside the active checkout so research never switches or disturbs the Wayfinder branch.
3. Assign one unique `docs/research/<name>.md` artifact path.
4. Start every branch from the caller-specified base. If a branch or worktree path already exists, choose a unique suffix; never overwrite it.
5. Execute one ready issue in the main session or multiple independent ready issues in parallel Research workers.
6. Commit only that issue's research artifact on its assigned branch. Do not commit unrelated worktree changes.
7. Return the issue name, direct answer, limitations, branch, commit hash, artifact path, and any newly discovered research dependencies.

The main Wayfinder research session must account for the complete PRD boundary. A dedicated Research worker receives the exact PRD member paths relevant to its bounded question plus the product-wide root constraints; it must not independently enumerate the corpus. Cite exact PRD paths and locations for claims about accepted scope or behavior.

The main session validates every worker return before using it. Wayfinder owns issue comments, closure, map updates, dependency wiring, and deliberate integration of research commits.

When research is required in the middle of a grilling issue, use the same one-main/many-parallel rule. Return all required results to the active Grilling question tree, then resume that same grilling issue. Research that is merely a consequence of the accepted grilling answer remains open for later.

## Worker Return Contract

A dedicated Research worker returns exactly one task result containing:

- task or issue name;
- direct answer;
- artifact path;
- material limitations and unresolved facts;
- branch and commit hash when assigned; and
- follow-up research questions, clearly marked as required dependencies or optional later work.

The worker does not aggregate sibling results, mutate issue trackers, update maps, merge branches, or choose what the caller does next.
