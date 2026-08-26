# Learning Record Format

Learning records live under `.learning/learning-records/` and use sequential names: `0001-<slug>.md`, `0002-<slug>.md`, and so on.

They capture evidence that changes what should be taught next: demonstrated understanding, established prior knowledge, corrected misconceptions, or a changed mission.

## Template

```markdown
# <What was learned or established>

<One to three sentences stating the understanding and why it changes future teaching. Include concrete project paths when they are material.>
```

## Optional Sections

Include only when useful:

- `Status: active | superseded by LR-NNNN`
- `## Evidence` — how the learner demonstrated the understanding.
- `## Implications` — what this unlocks or rules out next.

## Rules

- Scan existing records and increment the highest number.
- Do not record material merely covered.
- Do not duplicate a term already captured adequately in `.learning/GLOSSARY.md`.
- Mark contradicted records as superseded rather than deleting them.
- Link source paths when the understanding depends on a concrete project behavior.
