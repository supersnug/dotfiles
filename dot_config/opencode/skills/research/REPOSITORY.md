# Repository Research

Use this guide when the research question depends on the current repository's behavior, structure, data, configuration, tests, or history.

## Evidence Priority

Prefer evidence in this order when sources disagree:

1. Executable behavior and focused reproduction.
2. Tests that currently run and assert the behavior.
3. Runtime contracts, schemas, migrations, and configuration actually consumed by the project.
4. Current implementation source.
5. Project documentation and comments.
6. Historical commits, issues, and superseded files.

The order is not absolute: a failing test is evidence of a mismatch, not proof that either the test or implementation is correct. State conflicts rather than flattening them.

## Process

1. Identify the entry points, symbols, paths, or commands likely to own the answer.
2. Trace the relevant behavior end to end instead of sampling isolated files.
3. Search alternate names and boundaries before concluding something is absent.
4. Run the narrowest safe command that can distinguish competing interpretations.
5. Use history only when the question asks why something exists or current evidence is ambiguous.
6. Record current behavior separately from intended behavior and historical behavior.

## Citations

Cite concrete project-relative paths and symbols. Include line ranges when stable and useful, but prefer symbol names when generated or frequently edited files make lines brittle. For command evidence, record the exact command, relevant result, and environment assumptions. For history, cite commit hashes.

## Failure Modes

- Do not infer runtime behavior from filenames or type declarations alone.
- Do not treat a comment, issue, or old ADR as stronger than current executable evidence.
- Do not run broad destructive commands to answer a narrow question.
- Do not present an unexecuted test as proof that behavior passes.
- Do not confuse absence from one search path with absence from the repository.
