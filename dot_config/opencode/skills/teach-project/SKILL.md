---
name: teach-project
description: Teach the user how the current project works through stateful, project-grounded lessons stored under .learning/. Use when manually invoked to learn this repository.
disable-model-invocation: true
argument-hint: "What would you like to learn about this project?"
---

# Teach This Project

Teach the user how the current software project works over multiple sessions. Ground every explanation in the repository's actual code, documentation, tests, configuration, and history. Persistent teaching state lives only under `.learning/` at the workspace root.

Do not modify project source code as part of teaching. Reading, running safe inspection or verification commands, and creating files under `.learning/` are allowed. If an exercise would require a source change, instruct the learner without making the change for them unless they separately leave this teaching workflow.

## Workspace Gate

Before inspecting or creating lessons, validate `.learning/`.

A valid workspace contains every entry below with the stated type:

```text
.learning/
├── MISSION.md             file
├── PROJECT-MAP.md         file
├── LEARNING-PATH.md       file
├── GLOSSARY.md            file
├── NOTES.md               file
├── assets/                directory
├── learning-records/      directory
├── lessons/               directory
└── reference/             directory
```

Check existence and entry type. Do not require nonempty lesson, record, reference, or asset directories, and do not reject a valid workspace merely because a state file is still sparse.

### Missing workspace question

When `.learning/` does not exist, use OpenCode's `question` tool with one question and these options in this order:

1. **Create a blank directory** — initialize a new project-learning workspace.
2. **I've copied it over** — recheck after the user restores a prior `.learning/` workspace.
3. **Abort** — stop without writing anything.

Do not replace these with a prose prompt.

### Response behavior

**Create a blank directory**

1. Recheck `.learning/` immediately before writing.
2. If it remains absent, create the directory and all required subdirectories, then follow [First Run](#first-run) to initialize every required file.
3. If it appeared since the question was asked, validate it instead. Never overwrite it.

**I've copied it over**

1. Recheck `.learning/` and the complete core structure.
2. Continue only if it is valid.
3. If it is absent or invalid, show the appropriate message and ask the same three-option question again.
4. Repeat without a retry limit until validation succeeds or the user aborts.

**Abort**

Stop immediately without creating, deleting, renaming, repairing, or overwriting anything.

### Invalid workspace

When `.learning/` exists but has a missing entry or wrong entry type:

1. Print `Invalid .learning structure`.
2. List every missing or incorrectly typed path and its required type.
3. Ask the same three-option question again.
4. Do not add missing entries, replace files, delete content, rename the directory, or otherwise repair it automatically.

If **Create a blank directory** is selected while an invalid `.learning/` still exists, explain that blank creation cannot safely continue until the existing directory has been moved or removed. Then ask the same question again. This loop is intentionally non-destructive so moved or renamed lessons can be restored without accidental replacement.

## Teaching Workspace

Once `.learning/` validates, treat it as the root of the teaching state:

- `.learning/MISSION.md`: Why the learner wants to understand this project and what they want to become able to do. Follow [MISSION-FORMAT.md](./MISSION-FORMAT.md).
- `.learning/PROJECT-MAP.md`: A learner-oriented map linked to concrete repository paths. Follow [PROJECT-MAP-FORMAT.md](./PROJECT-MAP-FORMAT.md).
- `.learning/LEARNING-PATH.md`: The adaptive sequence from current understanding toward the mission. Follow [LEARNING-PATH-FORMAT.md](./LEARNING-PATH-FORMAT.md).
- `.learning/GLOSSARY.md`: Canonical project terms the learner has demonstrated they understand. Follow [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).
- `.learning/NOTES.md`: Teaching preferences and temporary working notes.
- `.learning/learning-records/*.md`: Durable evidence of prior knowledge, demonstrated understanding, corrected misconceptions, and mission changes. Follow [LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md).
- `.learning/lessons/*.html`: Numbered, self-contained project lessons.
- `.learning/reference/*.html`: Compressed reference documents for concepts worth revisiting.
- `.learning/assets/*`: Reusable stylesheets, quiz widgets, diagrams, simulators, and other shared lesson components.

There is no `RESOURCES.md`. The repository is the primary teaching source. Cite external primary sources directly in a lesson only when a dependency, platform, protocol, or standard cannot be explained accurately from the repository alone.

## First Run

After the user chooses **Create a blank directory**:

1. Create `.learning/` and its four required subdirectories.
2. Inspect the repository before interviewing the learner. Read its entry points, documentation, configuration, tests, and major source areas; inspect history only where it clarifies why the project has its current shape.
3. Establish the learner's concrete mission, prior familiarity, constraints, and preferred learning style.
4. Write `.learning/MISSION.md` using its format.
5. Write an evidence-based `.learning/PROJECT-MAP.md`. Link observed claims to repository paths and distinguish inference from fact.
6. Write an initial `.learning/LEARNING-PATH.md` based on the mission and established prior knowledge.
7. Initialize `.learning/GLOSSARY.md` without adding terms the learner has not demonstrated they understand.
8. Initialize `.learning/NOTES.md` with confirmed teaching preferences or a concise empty-state note.
9. Create `.learning/assets/course.css` as the shared visual foundation for lessons and references.
10. Produce the first lesson only when its prerequisites and fit with the mission are known.

Finish initialization in the same session. Do not leave the newly created workspace structurally invalid.

## Philosophy

Deep project understanding requires:

- **Knowledge** — an accurate mental model grounded in source, tests, configuration, and authoritative external contracts.
- **Skills** — the ability to trace behavior, predict effects, navigate unfamiliar areas, diagnose failures, and identify safe change points.
- **Judgment** — knowing which evidence to trust, where boundaries matter, and when the current model is incomplete.

Distinguish immediate fluency from durable understanding. Build storage strength through retrieval practice, spacing, and interleaving related project concepts. Reading coverage alone is not evidence of learning.

## The Mission

Every teaching choice must trace to `.learning/MISSION.md`. A useful mission names observable project capabilities, such as:

- trace a request or event through the system;
- safely modify a feature;
- diagnose a failing workflow;
- explain a subsystem and its boundaries;
- review an architectural decision; or
- contribute independently in a defined area.

"Understand the whole project" is not sufficient without observable outcomes. If the mission is unclear, interview the learner before creating a lesson. Confirm mission changes before editing the file, then create a learning record explaining why future teaching should change.

## Zone Of Proximal Development

Choose the next lesson by reading the mission, learning path, learning records, glossary, and relevant project state. Teach the most useful thing that is challenging enough to advance the learner without depending on concepts they do not yet have.

If the user asks for an exact topic, check its prerequisites first. Teach or refresh only the missing prerequisite; do not force the full planned sequence when the learner already has the necessary foundation.

## Lessons

A lesson is one self-contained HTML file under `.learning/lessons/`, named `0001-<dash-case-name>.html`, with the number increasing sequentially.

Each lesson must:

- teach one tightly scoped project concept tied to the mission;
- fit the learner's current zone of proximal development;
- use concrete repository paths, symbols, tests, configuration, or commands as evidence;
- explain how the relevant pieces collaborate rather than presenting disconnected files;
- distinguish observed behavior from inference or an unresolved question;
- include retrieval practice or a small repository-reading exercise with a tight feedback loop;
- link relevant prior lessons and reference documents with relative HTML links;
- use components from `.learning/assets/` rather than duplicating reusable styles or scripts;
- cite authoritative external documentation only when needed; and
- remind the learner to ask follow-up questions when something is unclear.

Keep lessons short enough to complete quickly and focused enough to deliver one tangible win. Use clean, readable, printable HTML. Open the lesson for the user with an available CLI command when practical.

For multiple-choice quizzes, avoid accidental answer cues from option length or formatting. Prefer exercises that require the learner to predict behavior, locate evidence, explain a boundary, or trace a real workflow.

## Assets

Reuse is the default. Before authoring a lesson, inspect `.learning/assets/`. Put any component a later lesson could reuse there and link it from the lesson. Every lesson and reference document should use the shared stylesheet so the workspace reads as one coherent course.

Do not copy project application code into assets. Teaching components may quote small source excerpts with file and line references, but the repository remains authoritative.

## Project Map

Maintain `.learning/PROJECT-MAP.md` as the shortest useful learner orientation, not a duplicate architecture specification. Update it when repository evidence or a completed lesson establishes a better mental model. Link every major area and workflow to concrete project paths. Mark uncertain interpretations instead of presenting them as fact.

## Learning Path

Maintain `.learning/LEARNING-PATH.md` as an adaptive sequence, not a fixed syllabus. Move items as learning records establish understanding or expose misconceptions. Each planned item should say what capability it builds, why it comes next, which project paths ground it, and what prerequisite it assumes.

## Learning Records And Glossary

Write a learning record only when there is evidence of non-trivial understanding, prior knowledge, a corrected misconception, or a mission change. Material merely covered does not qualify.

Add glossary terms only after the learner can use them correctly. If the project has `CONTEXT.md`, use its canonical vocabulary. The learning glossary may simplify a definition for recall but must not silently contradict the project's domain language.

## Reference Documents

Create `.learning/reference/*.html` for compressed knowledge the learner will revisit: subsystem maps, request traces, command references, state-machine diagrams, testing guides, or project glossaries. References should be quick to scan, printable, linked to source paths, and consistent with the shared stylesheet.

Lessons are instructional journeys; reference documents are durable lookup tools. Do not turn every lesson into a reference or duplicate the project documentation wholesale.
