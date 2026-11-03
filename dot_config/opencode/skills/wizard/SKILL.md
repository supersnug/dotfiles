---
name: wizard
description: Generate an interactive bash wizard for human-only steps, including Implement and Update orchestrator handoffs. Use for infrastructure provisioning, credentials or CI secrets, third-party dashboards, approvals, physical actions, one-off migrations and cutovers, or Implement's Final Alignment line-counter prerequisite. Don't invoke this for other steps an agent can perform.
---

# Wizard

A **wizard** is a bash script that walks a human, step by step, through a manual procedure that's tedious to do by hand and tedious to re-explain to an AI every time. It opens each URL, says exactly what to click and copy, captures the values, writes them where they belong (`.env`, GitHub secrets), confirms at every stage, and shows how many stages are left. It might configure third-party services, run a one-off migration, or move the project from one state to another.

The delightful UX is already solved by [template.sh](template.sh) — stage-by-stage progress, confirmation gates, cross-platform URL opening (including WSL), hidden secret entry, idempotent `.env` upserts, `gh secret`/`gh variable` writes, and a closing summary. **Your job is only to scope the procedure and author its stages.** The library above the `STAGES` marker is identical in every wizard; that consistency is the point — never hand-edit it.

A wizard is ephemeral by default — built for one run, saved to a scratch or `scripts/` path, deleted when the job's done. Commit it only when the user wants a repeatable setup path that should live in the repo.

## Determine Context

Use **Implement context** only when the active `implement` orchestrator explicitly invokes Wizard for a specific `REQUEST_HUMAN_ACTION`. The presence of `.temp/subagents.md`, workflow signals, `docs/.generated/`, an implementation branch, or other implementation artifacts does not activate this context by itself.

Use **Update context** only when the active `update` orchestrator explicitly invokes Wizard for a specific human-only action blocking the current update. The presence of update commits, review findings, selected documentation, or an update branch does not activate this context by itself.

Every other invocation uses **general context**, regardless of whether the repository happens to contain implementation workflow artifacts.

## Implement Context

Only the orchestrator may invoke this skill from the `implement` workflow. Programmer, Database Engineer, Test Engineer, Runtime Code Reviewer, and code-review subagents must report human-only work through `REQUEST_HUMAN_ACTION` and may not invoke `wizard` themselves.

The orchestrator invocation must provide:

- `RUN_ID` and project root;
- human-action request ID;
- exact `.temp/subagents.md` request path, 1-based offset, and limit;
- expected outputs or artifacts;
- secret classification for every captured value;
- safe verification contract;
- blocked work that resumes after completion;
- complete authoritative and supplementary manifests with per-path statuses.

If the orchestrator explicitly invokes Implement context but any required field is missing, return `invalid-implement-invocation` with the missing field names. Do not fall back to general context and do not generate a partial wizard.

Read exactly the supplied coordination span and verify that it is the expected `REQUEST_HUMAN_ACTION`. Do not search or scan the ledger. Read only project files needed to author accurate stages. Preserve the implement workflow's prohibition on reading `docs/features/` and `docs/increments/` contents. Read PRD details only through exact paths in the supplied authoritative manifest and never enumerate `docs/prd/` independently. When source context is needed, treat every present authoritative-manifest member as co-authoritative and every supplementary-manifest member as equal non-authoritative context that cannot create or override a required manual action.

Before generating anything, verify that the task genuinely requires human access, credentials, approval, dashboard interaction, physical action, another capability unavailable to the orchestrator and its agents, or the user's explicit selection of line-counter installation at Implement's Final Alignment sizing gate. That sizing-gate selection is a narrow exception: treat global package-manager or system-tool mutation as human-owned even when an agent could technically invoke part of it. If no condition applies, return `not-human-only` with the reason instead of creating a wizard.

For a Final Alignment line-counter request, require the supplied span to include detected OS, distribution and version when available, architecture, available package managers, requested install class (`faster` or `any`), target counter, and safe verification contract. Prefer `scc`, then `tokei`; choose another counter only when neither has a supported installation path. Consult current official installation documentation rather than inventing package names or commands. Generate focused stages that explain the system change, request confirmation before privilege escalation or package-manager mutation, install for the detected OS and architecture, then verify executable path, version, and a harmless sample whose physical-line total is known. Do not run the installer, alter the project, or record package-manager credentials. Return the non-secret verification output contract to the orchestrator.

By default write the script to `.temp/wizards/<RUN_ID>-<REQUEST_ID>.sh`. Create one focused stage per human action and preserve the template library unchanged. The generated script may contain variable names, URLs, commands, and hidden prompts, but never embeds a secret value. It must not read or write `.temp/subagents.md`; the orchestrator owns ledger signals.

Validate the script with `bash -n` and `shellcheck` when available, make it executable, and statically trace every expected output to its destination and verification step. Do not run it end to end.

Return a structured handoff containing:

- request ID and request span;
- script path;
- ordered stage list;
- expected non-secret outputs and destinations;
- names, but never values, of secret outputs;
- exact command the user runs;
- safe verification steps for the orchestrator;
- cleanup rule: delete the ephemeral script after verified completion unless the user requests a repeatable checked-in wizard.

The orchestrator appends `WIZARD_READY`, asks the user to run the script, verifies completion, and appends `HUMAN_ACTION_RESOLVED`. After the requesting worker's previous prompt turn completes, it re-invokes that worker through the `subagent` tool with its retained `sessionID`, but an orchestrator-originated Final Alignment line-counter request resumes the blocked sizing gate directly without invoking a worker. This skill never appends those signals and never claims the human action completed.

## Update Context

Only the orchestrator may invoke this context from the `update` workflow. The invocation must provide:

- project root and a unique human-action ID;
- the exact manual action and why it is human-owned;
- required account, dashboard, credential, approval, physical, or system access;
- expected outputs or artifacts and secret classification for each value;
- a safe verification contract and the blocked Update work;
- the user's invocation text; and
- every exact selected or root-expanded documentation path relevant to the action.

If a required input is missing, return `invalid-update-invocation` with the missing field names. Do not fall back to general or Implement context or generate a partial wizard.

Verify first that the action genuinely requires human access or authority unavailable to the orchestrator. If not, return `not-human-only`. Under `docs/`, read applicable `docs/agents/` instructions and only the exact `docs/product-specification.md`, `docs/prd/...`, `docs/features/...`, `docs/research/...`, or other documentation paths supplied by the orchestrator's immutable selection manifest. The orchestrator has already expanded a selected PRD root; do not enumerate documentation directories, discover adjacent files, follow documentation links, read `.temp/subagents.md`, or emit implementation signals.

By default write the ephemeral script to `.temp/wizards/update-<ACTION_ID>.sh`. Preserve the template library unchanged, never embed secrets, validate with `bash -n` and `shellcheck` when available, make it executable, and do not run it end to end.

Return a structured Update handoff containing the action ID, script path, stages, expected non-secret outputs and destinations, secret names without values, exact run command, safe verification steps, blocked work, and cleanup rule. The Update orchestrator gives the command to the user, verifies completion without exposing secrets, deletes the ephemeral script unless the user requested a checked-in tool, and resumes the blocked phase. This skill never claims the action completed.

## General Context

Use the original Wizard process below. Inspect the repository and clarify the procedure with the user, choose an appropriate scratch or `scripts/` destination, generate and validate the script, and hand it directly to the user.

General context does not read workflow ledger spans, use `RUN_ID` or request IDs, assume `.temp/wizards/`, emit implementation signals, or return workflow-resume evidence. The normal ephemeral-versus-repeatable decision still applies.

## Shared Process

### 1. Scope the procedure

Work out every manual step the human must take and every value that gets captured along the way. Read the repo first — don't ask cold:

- For setup: `.env`, `.env.example`, `.env.*`, `README`, `docker-compose*`, framework config, and `.github/workflows/*` (every `secrets.*` / `vars.*` reference is a value the wizard must produce).
- For a migration or transition: the current state, the target state, and the irreversible actions between them.

Then show the user the ordered list of stages and the values each produces, and confirm — they may add, drop, or reorder. In Implement context, the supplied confirmed `REQUEST_HUMAN_ACTION` span and orchestrator invocation satisfy this authoring confirmation; do not contact the user or create an intermediate unrecorded approval. In Update context, the supplied confirmed human-action contract and orchestrator invocation satisfy the same authoring confirmation. The generated script still confirms before privilege escalation or irreversible mutation when required.

**Done when:** every stage is named in order, and for each captured value you know (a) where the human gets it, (b) where it's written (`.env`, a GitHub secret, both, or nowhere — some stages are pure actions), and (c) whether it's secret (hidden entry) or public.

### 2. Map each stage's journey

For each stage, write the precise path a human follows: which URL to open, what to do there, where a value is shown, which variable it fills — e.g. "Dashboard → Developers → API keys → Reveal test key → copy". Where you don't actually know the current UI or exact command, say so and ask the user or consult authoritative documentation — never invent steps that may not exist.

**Done when:** every stage traces to concrete instructions a stranger could follow.

### 3. Author the wizard

Copy `template.sh` to the target path. Replace the example stage with one `stage` per step, in dependency order. Use the library helpers — `stage`, `say`/`step`, `open_url`, `ask`/`ask_secret`, `write_env`, `set_secret`/`set_var`, `pause`/`confirm` — and set `TOTAL_STAGES` to the number of stages you wrote.

Hold the bar the template sets: open the URL before asking for its value, use `ask_secret` for anything secret, `write_env` every persisted value, `set_secret` only the values CI actually needs, and `confirm` before any irreversible action. Each `stage` clears the screen so only the current step is visible — keep a stage to one focused task so nothing the human needs scrolls away. Don't touch the library above the marker.

### 4. Verify and hand off

- `bash -n <script>`; run `shellcheck` if available.
- `chmod +x <script>`.
- Don't run it end-to-end yourself — it opens browsers and blocks on human input. Trace it statically instead: every value from step 1 is captured and lands where step 1 said, and every `set_secret` name exactly matches a `secrets.*` reference in CI.
- Tell the user how to run it. If it's a repeatable setup path, commit it and link it from the README so the next person runs the script instead of asking an AI.
