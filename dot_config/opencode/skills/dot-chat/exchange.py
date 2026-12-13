"""Shared, per-computer conversation state; both skill clients use this module."""

from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import re
import uuid


HOME = Path.home() / ".local/share/opencode-dot"
ACTIONS = ("open", "reply", "pause", "resume", "end")
LABEL = "[This message was generated autonomously by an AI agent.]"


def marker(action, exchange, event):
    return f"[dot-chat/v1 {action} {exchange} {event}]"


@contextmanager
def session_file(session):
    if not re.fullmatch(r"ses[\w-]+", session):
        raise SystemExit("Expected an OpenCode session ID.")
    folder = HOME / "sessions"
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    path = folder / (session + ".json")
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield path, json.loads(path.read_text()) if path.exists() else {}


def save(path, state):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state) + "\n")
    os.replace(temp, path)


def transmit(session, action, exchange, deliver):
    """Record the intended transition before delivery; never replay an uncertain send."""
    with session_file(session) as (path, state):
        if state.get("pending"):
            raise SystemExit("Delivery is unconfirmed. Inspect state and transcripts before resolving it.")
        phase = state.get("phase", "ended")
        if action == "open":
            if exchange or phase != "ended":
                raise SystemExit("Open starts a new exchange; finish or resume the existing one.")
            exchange = uuid.uuid4().hex
        elif not exchange or exchange != state.get("exchange"):
            raise SystemExit("Use the exchange ID from the marker or state on this computer.")
        allowed = {"open": {"ended"}, "reply": {"active"}, "pause": {"active"},
                   "resume": {"paused"}, "end": {"active", "paused"}}
        if phase not in allowed[action]:
            raise SystemExit(f"Cannot {action} an exchange that is {phase}.")
        event = uuid.uuid4().hex
        phase = {"pause": "paused", "end": "ended"}.get(action, "active")
        update = {"exchange": exchange, "phase": phase, "event": event, "action": action}
        save(path, {**state, "pending": update})
        result = deliver(marker(action, exchange, event), exchange)
        save(path, update)
        return {**update, **result}


def reconcile(session, event, sent):
    with session_file(session) as (path, state):
        pending = state.get("pending", {})
        if pending.get("event") != event:
            raise SystemExit("That event is not pending for this session.")
        del state["pending"]
        state = pending if sent else state
        save(path, state)
        return state
