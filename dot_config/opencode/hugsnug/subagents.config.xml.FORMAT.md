# `subagents.config.xml` Format

This is the authoritative format for the project file
`docs/subagents.config.xml`. The file is XML 1.0, UTF-8, and has exactly one
`<subagents-config version="1">` root. The four required child sections occur
in this order: `basic`, `advanced`, `experimental`, and `custom`.

The templates shipped beside this document are named
`subagents.config.TEMPLATE.xml` and `subagents.custom.TEMPLATE.xml`. They are
source templates, not project configuration files. Implement copies them to
`docs/` when the corresponding project file is absent.

## Metadata

The root may contain one first child `<metadata>`. If absent, ownership is
`user`. Implement-created or Implement-modified files use:

```xml
<metadata owner="agent" generated-by="implement" generated-at="..." />
```

`owner` is `user` or `agent`. `generated-by` is required when `owner="agent"`;
`generated-at` is required on a project file created or modified by Implement.
Agent-owned files may be optimized without a
prompt. User-owned files require the Apply changes, Review changes, or Don't
apply changes choice before non-experimental optimization. Optimization never
changes experimental values.

## Value Rules

- Boolean values are lowercase `true` or `false`.
- Integers are non-negative decimal integers unless stated otherwise.
- Durations use `ms`, `s`, or `m`.
- Sizes use `KB`, `MB`, or `GB`.
- Paths are project-relative POSIX paths and must remain inside the project.
- Unknown elements, attributes, settings, and enum values are invalid.
- Every setting supported by Implement is listed in this document; there are
  no undocumented settings.

## Basic Settings

| Name | Type | Default | Purpose |
| --- | --- | --- | --- |
| `Enabled` | boolean | `true` | Enable configuration processing. |
| `LedgerPath` | path | `.temp/subagents.md` | Coordination ledger location. |
| `CreateLedger` | boolean | `true` | Create the ledger when absent. |
| `RequireLedgerEntries` | boolean | `true` | Require serialized ledger appends. |
| `RecordContextLoaded` | boolean | `true` | Record authority-load evidence. |
| `RecordWorkerFinished` | boolean | `true` | Require terminal worker entries. |
| `PreserveLedgerHistory` | boolean | `true` | Never truncate ledger history. |
| `MaxParallelWorkers` | integer | `2` | Maximum independent workers. |
| `DefaultTimeout` | duration | `120s` | Default worker turn timeout. |
| `AskBeforeChangingUserConfig` | boolean | `true` | Enable optimization approval. |

## Advanced Settings

These settings are non-experimental and are always eligible for use.

| Name | Type | Default | Purpose |
| --- | --- | --- | --- |
| `EnableExperimental` | boolean | `false` | Permit regular experimental settings. |
| `StrictXmlValidation` | boolean | `true` | Reject invalid or unknown XML. |
| `RejectSymlinkedConfig` | boolean | `true` | Reject symlinked config files. |
| `RequireVersion` | boolean | `true` | Require the root version. |
| `ValidateBeforeRun` | boolean | `true` | Validate before starting workers. |
| `FailClosedOnInvalidConfig` | boolean | `true` | Stop on invalid configuration. |
| `ReadProjectInstructions` | boolean | `true` | Load applicable instructions. |
| `RequireGeneratedUniversal` | boolean | `true` | Require generated universal docs. |
| `RequirePrd` | boolean | `false` | Require the project PRD. |
| `AllowMissingPrdWithApproval` | boolean | `true` | Allow approved PRD absence. |
| `MaxRepairCycles` | integer | `0` | Repair limit; zero means unlimited. |
| `MaxHumanRequests` | integer | `0` | Human-request limit; zero means unlimited. |
| `RetainWorkerSessions` | boolean | `true` | Retain coding workers within a cycle. |
| `RequireIndependentVerification` | boolean | `true` | Run verification workers independently. |
| `RequireTddVerification` | boolean | `true` | Require TDD verification evidence. |
| `RequireRuntimeReview` | boolean | `true` | Require runtime review evidence. |
| `RunFinalAlignment` | boolean | `true` | Run final alignment when applicable. |
| `FinalAlignmentFileThreshold` | integer | `150` | File-count skip threshold. |
| `FinalAlignmentVirtualFileThreshold` | integer | `150` | Virtual-file skip threshold. |
| `VirtualFileLineDivisor` | integer | `2000` | Lines per virtual file. |
| `PreferredLineCounter` | enum | `auto` | `auto`, `scc`, `tokei`, or `cloc`. |
| `RequireCommitBeforeCodeReview` | boolean | `true` | Require a commit before review. |
| `RunFullCodeReview` | boolean | `true` | Run the final code review. |
| `ReviewThirdFailureAction` | enum | `ask` | `ask`, `continue`, or `stop`. |
| `CleanupTemporaryArtifacts` | boolean | `true` | Remove ephemeral artifacts. |
| `RequireExactLedgerSpans` | boolean | `true` | Require append-helper spans. |
| `LedgerAppendHelper` | string | `builtin` | Use `builtin` or a configured helper path. |
| `LedgerInspector` | string | `builtin` | Use `builtin` or a configured inspector path. |
| `EmitConfigSummary` | boolean | `true` | Record effective settings safely. |
| `RedactSecretsInLedger` | boolean | `true` | Prevent secrets entering the ledger. |

## Experimental Settings

The following is the authoritative experimental catalog. Every setting below
has a defined phase, motivation, behavior, observable evidence, and preserved
invariant. Every setting defaults to `false` in the template, except enum
settings whose documented default is used. A setting is ignored unless its
complete gate chain is enabled.

The dependency gates are part of the experimental section:

```xml
<experimental>
  <EnableExtraExperimental>false</EnableExtraExperimental>
  <extra-experimental>
    <EnableXXExperimental>false</EnableXXExperimental>
    <XXExperimental />
  </extra-experimental>
</experimental>
```

### Regular Experimental

These settings require `advanced/EnableExperimental=true`.

| Name | Type | Default | Purpose |
| --- | --- | --- | --- |
| `ParallelManifestChecks` | boolean | `false` | Runs independent Phase 0 existence, regular-file, and path-boundary checks concurrently. It records each check, result, and concurrency batch, reports the complete ordered error set, and never reads forbidden directories or alters manifest membership. |
| `VerificationCommandConcurrency` | boolean | `false` | Runs only explicitly independent Test Engineer validation commands concurrently. It records every started command and exit result, still requires every required command and TDD evidence for a pass, and never lets a later pass hide an earlier failure. |
| `RepairFindingGrouping` | boolean | `false` | Groups only findings explicitly linked by diagnosis evidence while retaining every finding ID and acceptance condition. Severity order and authority precedence remain unchanged. |

### ExtraExperimental

These settings require `advanced/EnableExperimental=true` and
`experimental/EnableExtraExperimental=true`.

| Name | Type | Default | Purpose |
| --- | --- | --- | --- |
| `CrossWorkerRequestBatching` | boolean | `false` | Delivers multiple already-accepted requests to the same retained worker in one prompt turn, with every request ID resolved separately. It may not combine conflicting scopes or dependencies, and each request still requires its own ledger evidence. |
| `HumanActionBatching` | boolean | `false` | Presents independent human-only requests together while retaining separate request IDs, secret classifications, resolutions, and verification. Dependent requests remain blocked until prerequisites resolve. |
| `RepairEvidenceSnapshot` | boolean | `false` | Stores a ledger-linked, read-only snapshot of exact failure spans for worker prompts. Workers still reload current authorities and the current diff; snapshots cannot contain mutable code or replace context loading. |

### XXExperimental (Low-Level)

These settings require all three gates, including
`experimental/extra-experimental/EnableXXExperimental=true`.

| Name | Type | Default | Purpose |
| --- | --- | --- | --- |
| `LedgerAppendDiagnostics` | boolean | `false` | Records lock acquisition, append, and returned-span diagnostics for the append helper without changing serialization or data. Diagnostics are non-authoritative; exact offsets and append ordering remain authoritative. |
| `PromptPatchAudit` | boolean | `false` | Requires every orchestrator prompt patch to include a before/after digest, request ID, allowed scope, and ledger span. Missing audit evidence blocks the prompt, and the setting cannot authorize a forbidden patch. |
| `ToolchainCapabilityProbe` | boolean | `false` | Performs a harmless, read-only capability probe and passes only executable name, version, and capability facts to the assigned worker. It may not install tools, change PATH, alter commands, or bypass human approval. |

Their requirements are fixed. The gate elements themselves are also subject
to the preceding gate:

1. Regular experimental settings require `advanced/EnableExperimental=true`.
2. `experimental/EnableExtraExperimental` is ignored unless
   `advanced/EnableExperimental=true`; ExtraExperimental settings require
   both that advanced gate and this experimental gate.
3. `experimental/extra-experimental/EnableXXExperimental` is ignored unless
   both preceding gates are true; XXExperimental settings require all three
   gates.

Implement must ignore experimental content when its parent gate is false and
must reject any experimental setting not listed in the catalog above.
Implement must never enable a gate while creating or optimizing a config.

## Custom Section

The section contains references only:

```xml
<custom>
  <setting ref="require-release-notes" value="true" />
</custom>
```

Every reference requires a matching definition in
`docs/subagents.custom.xml`. A missing custom file, unknown reference, invalid
value, unmet requirement, or cyclic custom requirement makes the reference
inactive and is a validation error under strict validation.

## Creation and Optimization

When the project config is absent, Implement copies the template, adjusts only
non-experimental defaults using project facts, marks it agent-owned, and keeps
every experimental gate false. When a user-owned config is suboptimal, it
proposes only non-experimental changes and asks the user to Apply changes,
Review changes, or Don't apply changes. Agent-owned configs are updated without
asking. Metadata identifies agent-created or agent-modified files.
