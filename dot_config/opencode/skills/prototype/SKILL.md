---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

# Prototype

A prototype is throwaway code that answers one question through human reaction. It produces a verdict, not production code. The caller decides what durable work follows.

## Determine Context

Use **Wayfinder context** only when Wayfinder explicitly invokes Prototype for an active `wayfinder:prototype` issue. The presence of a PRD, map, prototype issue, or `.temp/prototypes/` does not activate this context by itself.

Every other invocation uses **general context**.

## Assign The Workspace

The default prototype root is:

```text
.temp/prototypes/<unique-slug>/
```

Wayfinder always uses that root. In general context, use it unless the caller explicitly supplies another directory.

Before writing:

1. If this is a Git repository, check whether `.temp/` is ignored.
2. If it is not ignored, add exactly `.temp/` to `.gitignore` without changing unrelated rules or entries.
3. Choose a descriptive unique slug. If the target exists, add a suffix; never overwrite or reuse it.
4. Record the exact prototype directory as this run's owned path.

Never delete `.temp/`, `.temp/prototypes/`, another prototype, or another workflow's files. Cleanup may delete only the exact owned path after its result is safely captured.

## Pick A Shape

Identify the question before building:

- **Does this logic or state model feel right?** Read [LOGIC.md](./LOGIC.md).
- **What should this look like?** Read [UI.md](./UI.md).

The shapes produce different artifacts. If the question is ambiguous and the user is available, ask. If the caller already fixed the question, do not reopen it. If no clarification is possible, select the shape best supported by context and state the assumption visibly in the prototype.

## Shared Lifecycle

1. **State the question.** Write one precise question and observable completion condition before creating code.
2. **Load context.** Inspect only the project behavior, constraints, styles, data shapes, and planning sources needed to make the experiment credible.
3. **Build the smallest artifact.** Keep all prototype-owned files inside the assigned directory.
4. **Make it trivial to run.** Provide one command or a directly openable HTML file. Avoid unnecessary dependencies.
5. **Verify it opens.** Run the narrowest build, syntax check, or launch smoke test that establishes the human can evaluate it.
6. **Hand it to the human.** Open it when practical, explain what to try, and get an actual reaction.
7. **Iterate around the question.** Change only what helps answer the original question.
8. **Capture the verdict.** Record what the human accepted or rejected, why, important caveats, and resulting behavior implications.
9. **Return to the caller.** Do not promote code or select the next workflow.
10. **Clean up safely.** Delete only the owned directory after the verdict and any required durable document are captured.

If evaluation or capture is interrupted, preserve the owned directory and report its path as pending cleanup. Do not delete the only remaining evidence before the caller records the result.

## Rules For Both Shapes

- **Throwaway from the start.** Mark the artifact visibly as a prototype and keep it outside production source by default.
- **No production mutations.** Use representative, stubbed, in-memory, scratch, or read-only data. Never point a prototype at real destructive operations.
- **No persistence by default.** Add scratch persistence only when persistence itself is the question.
- **Skip production polish.** Add only the error handling and structure needed to evaluate the question reliably.
- **Surface relevant state.** Show what changed after actions or variant switches.
- **Stay runnable.** The artifact must remain easy for the human to reopen until its verdict is captured.
- **Return learning, not code.** Even a successful prototype is evidence for a later change, not production-ready implementation.

## General Context

In general context:

- do not assume a PRD, map, issue tracker, feature document, or increment exists;
- use `.temp/prototypes/<slug>/` unless the caller specifies another directory;
- return the verdict, reasoning, caveats, and affected behavior to the caller;
- let the caller decide whether code or documentation should change; and
- remove the prototype after the caller has safely captured the result.

If the caller chooses another directory, keep every file clearly marked as throwaway and apply the same exact-path cleanup rule.

## Wayfinder Context

Before building, load:

- the complete validated PRD corpus defined by [`PRD-CORPUS.md`](../brainstorming/PRD-CORPUS.md) as the co-authoritative product boundary;
- the actual Wayfinder map;
- the active prototype issue; and
- directly relevant feature, research, increment, and domain documents.

Wayfinder supplies or approves the issue question and completion condition. Keep the experiment inside the complete PRD boundary and under `.temp/prototypes/<issue-slug>/`. Cite exact root or detail requirements that constrain the experiment. Do not modify production source, planning documents, or tracker state.

After human evaluation, return:

- the issue name;
- the verdict and reasoning;
- accepted and rejected behavior;
- caveats or unresolved questions;
- exact PRD members and other planning artifacts affected by the result; and
- the exact scratch path awaiting cleanup.

The verdict alone is durable when the prototype only supplied disposable learning. Recommend a feature-document update when the result establishes reusable product behavior, an interaction contract, a state model, or detail needed by later issues or implementation. If it is unclear whether a document is warranted, ask the user before cleanup.

Wayfinder owns any planning-document update, resolution comment, issue closure, map update, and cleanup confirmation. Delete the owned prototype directory only after Wayfinder confirms the verdict and optional document are safely captured.
