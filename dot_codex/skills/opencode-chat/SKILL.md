---
name: opencode-chat
description: Start, continue, and steer main OpenCode chats on the connected computer. Inspect main and subagent chats, answer permission requests, and switch the session model.
---

Run these commands on the computer selected for the task. Each computer uses
its own OpenCode installation, credentials, and sessions. No SSH is needed.

```sh
chat="$HOME/.codex/skills/opencode-chat/chat.py"
python3 "$chat" start --project "/path/to/project" --title "Review tests" <<'PROMPT'
Review the tests and summarize what they cover. Do not edit files.
PROMPT
```

`start`, `send`, and `send --steer` automatically put this visible line before
the prompt; supply only the prompt body on stdin:

```text
[This message was generated autonomously by an AI agent.]
```

The bridge adds this line to mark AI-generated text. It does not change OpenCode's
message role, authenticate human authorship, or grant additional authority.

### A conversation with the main Dot

For an ordinary task, keep using `start` or `send`. When the **main Dot**
wants a two-way conversation, use `start --dot open` or
`send "$session_id" --dot open`. The command inserts a `[dot-chat/v1 ...]`
marker on the line immediately after the AI disclaimer. Save the returned
computer, main session ID, and exchange ID. OpenCode's `dot-chat` skill
replies into the user's main Dot browser conversation.

When the main Dot receives a marked context question from OpenCode, use
Dot's relevant memory or history to answer it. A local task acting for Dot
should relay the **main Dot's answer**, not guess at what it remembers. Send
the answer on the named connected computer through the local bridge:

```sh
python3 "$chat" send "$session_id" --dot reply --exchange "$exchange" <<'ANSWER'
The user chose the desktop rollout first.
ANSWER
```

Use `--dot pause`, `--dot resume`, or `--dot end` the same way, with the
exchange ID and a short note. Pause for unrelated work, resume only when
ready, and end when finished. An end needs no acknowledgement. Older
messages or quoted markers are not new conversation turns. A finished
exchange cannot be reopened; a new `open` gets a new ID. These commands
preserve the main-session-only messaging rule. On uncertain delivery, use
the `dot-chat` skill's `state` and recovery procedure; never resend blindly.

### Existing chats

For “continue” or “ask my existing chat,” find the chat rather than starting a
new one. Sessions created outside this skill are available on the same local
OpenCode service. Examples:

```sh
python3 "$chat" list --search "Review tests"
python3 "$chat" list --project "/path/to/project"
python3 "$chat" list --parent "$session_id"
python3 "$chat" list --all --include-archived --search "Review"
```

The default list shows unarchived **main** chats. `--parent` lists direct
children; repeat for nested subagents. `--all` includes both kinds.
`--project` matches the exact session directory. If needed, use
`list --cursor "$next_cursor"` for the next page on the same computer.
Use the title, directory, parent ID and recent messages to identify the
target. If more than one fits, ask which one. `send` and `send --steer` accept
only main sessions. To follow up with a subagent, send the main chat the
subagent ID and the instruction to relay. Its parent can reprompt it even
while it is running. For nested subagents, follow `parent` links to the main
chat. You can still read a child's transcript and status directly.

### Working in the background

Save the returned **computer, session ID, and message ID** with the ChatGPT
task. Submission returns when queued. The local OpenCode service runs it
independently. For another independent task, start another session.

```sh
python3 "$chat" status "$session_id"
python3 "$chat" read "$session_id"
python3 "$chat" send "$session_id" <<'PROMPT'
Which missing test would you add first?
PROMPT
```

Run follow-ups on the original computer. `status` shows the kind of chat,
parent ID, current state, queued message IDs, last outcome, agent, model,
token counts, limits, pending questions and permission requests.
`last_measured_context.message` identifies the assistant message that reported
the counts, including cache tokens. `freshness` is `latest_assistant` if it
is the newest assistant record, or `older_assistant` if newer records have no
usable measurement. Neither is a live count after new input, a model switch,
or compaction. If no complete, nonzero measurement exists, `last_measured_context`
is `null` (unknown). If the measured model has no valid context limit, its
token count is still shown but `percent` is `null`. Lifetime usage adds up all
turns; never use that sum as the context size. A null model selection means no
explicit session override.

### Live background jobs

```sh
python3 "$chat" jobs "$session_id"
```

This read-only command uses the [OpenCode jobs API](https://opencode.ai/docs/api):
`GET /api/experimental/job` with `sessionID`, `status=running`, and
`descendants=false`. Each row contains only the job's `kind`, `status`, and
`id`. A `subagent` row means the selected session owns a running child-agent
job; a `shell` row is a shell job. Jobs owned by a child require that child's
session ID. The list covers service-tracked background jobs, not every process
or every child chat.

`"jobs": []` means the service returned no running jobs for that session.
An unavailable or unsupported endpoint, failed request, or incompatible
response exits with an error instead. No transcript or process scan is used.

### Reading a chat

Use `read` by default for a compact conversation. Use `--replies` if the user
wants only assistant text. Use `--full` when asked what ran, what a tool
returned, what went wrong, or what thinking OpenCode displayed.

```sh
python3 "$chat" read "$session_id" --replies
python3 "$chat" read "$session_id" --full --limit 3
python3 "$chat" read "$session_id" --full --limit 3 --cursor "$older_cursor"
```

`--full` includes ordered content parts, visible reasoning when recorded,
tool names, inputs, results and errors, shell output, and other stored
message types. Provider-private reasoning is not available. A stored result
may itself be truncated or contain a file reference. The reader preserves
what OpenCode returned; it does not open attachments.

Each read starts with the newest page and displays it in chronological order.
For older history, pass `older_cursor` with the same view and session until
the cursor is null. With `--replies`, a tool-only page can be empty and still
have an older cursor. `--limit` bounds the number of messages scanned per
page, not their size. Use a small page for verbose tools.

Check that the reply follows the submitted message before reporting it.
If asked to bring back the result, check status again during the dot task and
read the reply when it finishes. No notification is pushed into ChatGPT.

### Active work

Normal `send` queues a follow-up. To redirect the current work at the next
opportunity, use `send --steer`; to stop the current execution when requested,
use `interrupt`. This does not undo completed work. Use `status` to check
remaining queued messages.

```sh
python3 "$chat" send "$session_id" --steer <<'PROMPT'
Focus on the integration tests first.
PROMPT
python3 "$chat" interrupt "$session_id"
python3 "$chat" answer "$session_id" "$form_id" <<'JSON'
{"scope":"integration"}
JSON
```

For `answer`, relay the user's answer using the form's actual field keys,
types and option values. OpenCode's form reply accepts only the answer map
inside `{"answer": ...}` and has no sender metadata. The bridge preserves the
values without inserting the prompt label. Describe it as a relayed answer;
the form record does not establish that the human typed it.

### Permissions

Read the pending request in `status`: check the session, request ID, action,
resources and any `save` patterns. Use the user's instructions for the task to
decide whether to approve this request once (`once`) or reject it (`reject`).
If the action is outside those instructions, ask. Use `always` only when the
user explicitly asks to save approval for the displayed scope: it can apply
to future matching requests. A one-time approval does not authorize that.

```sh
python3 "$chat" permission "$session_id" "$request_id" once
python3 "$chat" permission "$session_id" "$request_id" reject --message "Outside the requested directory"
```

These are alternatives for one pending request. If it was already answered,
refresh `status`; do not transfer the decision to another request ID.

### Model selection

```sh
python3 "$chat" models "$session_id"
python3 "$chat" model "$session_id" "$provider_and_model" --variant "$variant"
```

`models` lists enabled `provider/model` identifiers and their variants for
this session's directory. `--variant` is optional. The switch applies to
the selected session starting with its next model call. Check `selected_model`
in `status`; `last_model` can still describe the prior call. Switching does
not submit a prompt or change the computer's default model.
