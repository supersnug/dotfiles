# Issue tracker: Local Markdown

Planning issues for this repo live as Markdown files in `.scratch/`.

## Conventions

- One planning effort per directory: `.scratch/<effort>/`
- The Wayfinder map is `.scratch/<effort>/map.md`
- Child issues are files under `.scratch/<effort>/issues/`
- Comments and conversation history append under a `## Comments` heading

## When a skill says "publish to the issue tracker"

Create a new issue file under the relevant `.scratch/<effort>/issues/` directory, creating the directory if needed.

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path directly.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per issue.

- **Map**: `.scratch/<effort>/map.md` — the Notes / Decisions-so-far / Fog body.
- **Child issue**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records `grilling`, `research`, or `prototype`; a `Status:` line records `open`, `claimed`, or `resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. An issue is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.scratch/<effort>/issues/` for files that are open, unblocked, and unclaimed. Follow Wayfinder's loading rules: at most one grilling issue, with any required research/prototype issues, or one or more research/prototype issues without a grilling issue.
- **Claim**: set `Status: claimed` and save before working on each loaded issue.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.
