---
name: setup-project
description: Configure a repository for the engineering workflow by setting up its issue tracker, planning directories, and domain documentation layout. Run once before first use of Wayfinder or related engineering skills.
disable-model-invocation: true
---

# Setup Project

Scaffold the per-repository configuration and directories that the engineering workflow assumes:

- **Issue tracker** — where Wayfinder maps and issues live
- **Planning directories** — `docs/features/`, `docs/research/`, and `docs/increments/`; split PRD details may later live under `docs/prd/`
- **Domain docs** — where `CONTEXT.md` and ADRs live, and the consumer rules for reading them

This setup does not create, inspect, validate, or require the PRD root or `docs/prd/`. It is normally run before the PRD or any planning artifacts exist. Brainstorming or Brownfield creates `docs/prd/` lazily only when the user approves a split PRD; setup creates the other planning directories and leaves their contents to Wayfinder, research, and `to-universal`.

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config` — is this a GitHub repo? Which one?
- `AGENTS.md` and `CLAUDE.md` at the repo root — does either exist? Is there already an `## Agent skills` section in either?
- `CONTEXT.md` and `CONTEXT-MAP.md` at the repo root
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/` — does this skill's prior output already exist?
- `docs/features/`, `docs/research/`, and `docs/increments/` — which planning directories already exist? Do not inspect PRD contents or enumerate `docs/prd/`.
- `.scratch/` — sign that a local-markdown issue tracker convention is already in use
- Monorepo signals — a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or a populated `packages/*` with its own `src/`. Present only in a genuinely large multi-package repo; their absence means single-context, which is almost every repo.

Do not inspect for or configure triage. It is not part of this workflow.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order — one section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip Section B because it is fixed, and skip the Section C question when exploration found no monorepo.

**Section A — Issue tracker.**

> Explainer: The issue tracker holds Wayfinder's map and its grilling, research, and prototype issues. Pick the place this repo actually tracks planning decisions and investigations.

Default posture: Wayfinder is designed for GitHub. If a `git remote` points at GitHub, propose that. If a `git remote` points at GitLab (`gitlab.com` or a self-hosted host), propose GitLab. Otherwise (or if the user prefers), offer:

- **GitHub** — issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab** — issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Local markdown** — issues live as files under `.scratch/<effort>/` in this repo
- **Other** (Jira, Linear, etc.) — ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

Record the choice in `docs/agents/issue-tracker.md`.

**Section B — Planning directories.**

Always create `docs/features/`, `docs/research/`, and `docs/increments/` if missing. Do not ask about alternate locations, create placeholder planning documents, or inspect for a PRD.

**Section C — Domain docs.**

Default to **single-context** — one `CONTEXT.md` plus `docs/adr/` at the repo root. This fits almost every repo; record it without asking.

Offer **multi-context** — a root `CONTEXT-MAP.md` pointing to per-context `CONTEXT.md` files — only when exploration found monorepo signals. Then confirm which layout they want.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md` and `docs/agents/domain.md`
- The directories that will be created
- The Wayfinder labels that will be created when the selected tracker supports labels

Let them edit before writing.

### 4. Write

**Pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the user which one to create — don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa) — always edit the one that's already there.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Planning docs

Wayfinder plans from the complete PRD rooted at `docs/product-specification.md`; large products may have root-indexed domain details under `docs/prd/`. Feature plans live in `docs/features/`, research in `docs/research/`, and strictly formatted increments in `docs/increments/`.

### Domain docs

[one-line summary of layout — "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Create `docs/agents/`, `docs/features/`, `docs/research/`, and `docs/increments/` if missing. Do not create placeholder files merely to keep an empty directory in version control.

Write the agent docs using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md) — GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md) — GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md) — local-markdown issue tracker
- [domain.md](./domain.md) — domain doc consumer rules and layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description. Include equivalent Wayfinding operations for a map, child issues of type `grilling`, `research`, or `prototype`, blocking, frontier queries, claiming, and resolution.

When GitHub is selected, list existing labels and create any missing labels without modifying existing ones:

- `wayfinder:map`
- `wayfinder:grilling`
- `wayfinder:research`
- `wayfinder:prototype`

Use `gh label create` only for labels that do not already exist. When GitLab is selected, do the equivalent with `glab label create`. Local markdown needs no tracker labels. Never create `wayfinder:task`.

### 5. Done

Tell the user the setup is complete and that Wayfinder, `to-universal`, domain modeling, and issue-aware engineering skills will read these conventions. Mention they can edit `docs/agents/*.md` directly later; re-running this skill is only necessary to switch issue trackers, change domain layout, or repair the scaffold.
