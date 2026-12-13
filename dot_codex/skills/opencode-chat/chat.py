"""Manage a local OpenCode session from a connected-computer task."""

import argparse
import json
import math
from pathlib import Path
import re
import socket
import subprocess
import sys
from urllib.parse import urlencode


PROMPT_SOURCE = "[This message was generated autonomously by an AI agent.]"


def run_api(method, path, body=None, *, stderr=None):
    args = ["opencode", "api", method, path]
    if body is not None:
        args.extend(["--data", json.dumps(body)])
    return subprocess.run(args, stdout=subprocess.PIPE, stderr=stderr, text=True)


def request(method, path, body=None):
    result = run_api(method, path, body)
    if result.returncode:
        raise SystemExit(result.stdout.strip() or result.returncode)
    return json.loads(result.stdout) if result.stdout.strip() else None


def api(method, path, body=None):
    response = request(method, path, body)
    if "data" not in response:
        raise SystemExit(f"Unexpected OpenCode response: {response}")
    return response["data"]


def describe(info):
    return {
        "session": info["id"],
        "title": info.get("title"),
        "kind": "subagent" if info.get("parentID") else "main",
        "parent": info.get("parentID"),
        "directory": info["location"]["directory"],
        "updated_ms": info["time"]["updated"],
        "archived": "archived" in info["time"],
    }


def list_sessions(args):
    filters = {"limit": args.limit}
    if args.cursor:
        filters["cursor"] = args.cursor
    else:
        if not args.all:
            filters["parentID"] = args.parent or "null"
        if not args.include_archived:
            filters["archived"] = "false"
        if args.project:
            filters["directory"] = str(args.project.expanduser().resolve())
        if args.search:
            filters["search"] = args.search
    page = request("get", "/api/session?" + urlencode(filters))
    return {
        "sessions": [describe(info) for info in page["data"]],
        "next_cursor": page["cursor"].get("next") if page["data"] else None,
    }


def live_jobs(session):
    filters = urlencode({"sessionID": session, "status": "running", "descendants": "false"})
    unavailable = "Cannot list jobs: endpoint unavailable or unsupported for this session."
    invalid = "Cannot list jobs: incompatible response from the jobs endpoint."
    try:
        # CLI diagnostics and response bodies can include private job fields.
        result = run_api("get", "/api/experimental/job?" + filters, stderr=subprocess.DEVNULL)
    except (OSError, UnicodeError):
        raise SystemExit(unavailable) from None
    if result.returncode:
        raise SystemExit(unavailable)
    try:
        response = json.loads(result.stdout)
    except ValueError:
        raise SystemExit(invalid) from None
    if not isinstance(response, dict) or not isinstance(response.get("data"), list):
        raise SystemExit(invalid)
    jobs = []
    for job in response["data"]:
        if (not isinstance(job, dict) or job.get("sessionID") != session
                or job.get("status") != "running"
                or job.get("kind") not in ("shell", "subagent", "image", "video", "codemode")
                or not isinstance(job.get("id"), str) or not job["id"]):
            raise SystemExit(invalid)
        jobs.append({key: job[key] for key in ("kind", "status", "id")})
    return jobs


def project_models(info):
    location = urlencode({"location[directory]": info["location"]["directory"]})
    return api("get", "/api/model?" + location)


def model_options(info):
    return {
        f"{model['providerID']}/{model['id']}": [variant["id"] for variant in model["variants"]]
        for model in project_models(info) if model["enabled"]
    }


def token_total(tokens):
    if not isinstance(tokens, dict) or not isinstance(tokens.get("cache"), dict):
        return None
    counts = (tokens.get("input"), tokens.get("output"), tokens.get("reasoning"),
              tokens["cache"].get("read"), tokens["cache"].get("write"))
    # Counts must be exact, non-negative integers from the JSON service.
    for count in counts:
        if type(count) not in (int, float) or not 0 <= count <= 2**53 - 1 or count != int(count):
            return None
    return sum(int(count) for count in counts)


def model_limits(models, ref):
    if not isinstance(models, list) or not isinstance(ref, dict):
        return None
    if not all(isinstance(ref.get(k), str) and ref[k] for k in ("providerID", "id")):
        return None
    for model in models:
        if (isinstance(model, dict) and model.get("providerID") == ref["providerID"]
                and model.get("id") == ref["id"] and isinstance(model.get("limit"), dict)):
            return model["limit"]
    return None


def context_usage(path, info):
    query = {"type": "assistant", "order": "desc", "limit": 1}
    measurement = None
    last = None
    seen_cursors = set()
    while True:
        page = request("get", f"{path}/message?" + urlencode(query))
        if not isinstance(page, dict) or not isinstance(page.get("data"), list):
            break
        for message in page["data"]:
            if not isinstance(message, dict):
                message = {}
            if last is None:
                last = message
            total = token_total(message.get("tokens"))
            if total and isinstance(message.get("id"), str) and message["id"]:
                measurement = {"message": message["id"], "model": message.get("model"),
                               "freshness": "latest_assistant" if message is last else "older_assistant",
                               "used_tokens": total, "breakdown": message["tokens"]}
                break
        cursor_info = page.get("cursor")
        cursor = cursor_info.get("next") if isinstance(cursor_info, dict) else None
        if measurement or not page["data"] or not isinstance(cursor, str) or not cursor or cursor in seen_cursors:
            break
        seen_cursors.add(cursor)
        query = {"type": "assistant", "cursor": cursor, "limit": 5}

    models = project_models(info)
    if measurement:
        measured_limits = model_limits(models, measurement["model"])
        cap = (measured_limits or {}).get("context")
        valid_cap = type(cap) is int and cap > 0
        measurement.update(limits=measured_limits,
                           percent=round(100 * measurement["used_tokens"] / cap, 1) if valid_cap else None)
    last = last or {}
    model = info.get("model") or last.get("model")
    lifetime = info.get("tokens")
    cost = info.get("cost")
    valid_cost = type(cost) is int or (type(cost) is float and math.isfinite(cost))
    return {
        "selected_agent": info.get("agent"), "last_agent": last.get("agent"),
        "selected_model": info.get("model"), "last_model": last.get("model"),
        "model_limits": model_limits(models, model), "last_measured_context": measurement,
        "lifetime_tokens": lifetime if token_total(lifetime) is not None else None,
        "cost_usd": cost if valid_cost and cost >= 0 else None,
    }


def read_messages(path, args):
    query = {"limit": args.limit}
    if args.cursor:
        query["cursor"] = args.cursor
    else:
        query["order"] = "desc"
    if args.replies:
        query["type"] = "assistant"
    page = request("get", f"{path}/message?" + urlencode(query))
    items = []
    for message in reversed(page["data"]):
        if args.full:
            # Provider-native replay payloads aren't transcript output.
            item = {k: v for k, v in message.items() if k != "native"}
            if message["type"] == "assistant":
                item["content"] = [
                    {k: v for k, v in part.items() if k != "native"}
                    for part in message["content"]
                ]
        else:
            item = {k: message[k] for k in ("type", "id", "text", "error", "outcome") if k in message}
            if message["type"] == "assistant":
                item["text"] = "\n".join(
                    part["text"] for part in message["content"] if part["type"] == "text"
                )
                if args.replies and not item["text"]:
                    continue
        items.append(item)
    return {
        "messages": items,
        "older_cursor": page["cursor"].get("next") if page["data"] else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    start = subs.add_parser("start", help="Create a session and queue a prompt from stdin")
    start.add_argument("--project", type=Path, required=True)
    start.add_argument("--title")
    start.add_argument("--dot", choices=["open"], help="Invite the main session to a two-way Dot exchange")
    listing = subs.add_parser("list", help="Find existing chats (defaults to main, unarchived)")
    listing.add_argument("--project", type=Path)
    listing.add_argument("--search", help="Title contains this text")
    scope = listing.add_mutually_exclusive_group()
    scope.add_argument("--parent", help="List direct children of this session")
    scope.add_argument("--all", action="store_true", help="Include subagent chats")
    listing.add_argument("--include-archived", action="store_true")
    listing.add_argument("--limit", type=int, default=20)
    listing.add_argument("--cursor", help="Continue a previous filtered result")
    jobs = subs.add_parser("jobs", help="List running background jobs owned by one session")
    jobs.add_argument("session")
    for name in ("send", "status", "read", "interrupt", "answer", "permission", "models", "model"):
        sub = subs.add_parser(name)
        sub.add_argument("session")
        if name == "read":
            sub.add_argument("--limit", type=int, default=12)
            sub.add_argument("--cursor", help="Read an older page using the same view")
            view = sub.add_mutually_exclusive_group()
            view.add_argument("--full", action="store_true", help="Show all recorded transcript parts")
            view.add_argument("--replies", action="store_true", help="Show only assistant text replies")
        elif name == "send":
            sub.add_argument("--steer", action="store_true", help="Steer active work instead of queueing")
            sub.add_argument("--dot", choices=["open", "reply", "pause", "resume", "end"])
            sub.add_argument("--exchange", help="Exchange ID for reply, pause, resume, or end")
        elif name == "answer":
            sub.add_argument("form", help="Pending form ID; pass a JSON answer map on stdin")
        elif name == "permission":
            sub.add_argument("request", help="Pending permission ID from status")
            sub.add_argument("decision", choices=["once", "reject", "always"])
            sub.add_argument("--message", help="Explanation to include with the decision")
        elif name == "model":
            sub.add_argument("model", metavar="PROVIDER/MODEL", help="A model from the models command")
            sub.add_argument("--variant", help="Optional variant listed for this model")
    args = parser.parse_args()
    if args.command == "send" and bool(args.exchange) != (args.dot in ("reply", "pause", "resume", "end")):
        parser.error("--exchange is required only for --dot reply, pause, resume, or end.")
    if getattr(args, "limit", 1) < 1:
        parser.error("--limit must be positive.")
    if args.command == "list":
        print(json.dumps({"computer": socket.gethostname(), **list_sessions(args)}, ensure_ascii=False, indent=2))
        return
    if args.command in ("start", "send"):
        prompt = sys.stdin.read().rstrip("\r\n")
        if not prompt.strip():
            parser.error("Provide a non-empty prompt on stdin.")

    computer = socket.gethostname()
    if args.command == "start":
        project = args.project.expanduser().resolve()
        if not project.is_dir():
            parser.error(f"Directory does not exist: {project}")
        body = {"location": {"directory": str(project)}}
        if args.title:
            body["title"] = args.title
        session = api("post", "/api/session", body)["id"]
        print(f"Created session {session} on {computer}", file=sys.stderr, flush=True)
    else:
        session = args.session
        if not re.fullmatch(r"ses[\w-]+", session):
            parser.error("Expected an OpenCode session ID.")
    path = f"/api/session/{session}"
    output = {"computer": computer, "session": session}
    if args.command in ("start", "send"):
        if args.command == "send":
            parent = api("get", path).get("parentID")
            if parent:
                parser.error(f"Cannot send directly to a subagent. Its parent session is {parent}.")
        delivery = "steer" if getattr(args, "steer", False) else "queue"

        def submit(text):
            payload = {"text": text, "delivery": delivery}
            if args.dot:
                payload["skills"] = [{"id": "dot-chat"}]
            message = api("post", f"{path}/prompt", payload)
            return {"state": "queued", "message": message["id"], "delivery": message["delivery"]}

        if args.dot:
            sys.path.insert(0, str(Path.home() / ".config/opencode/skills/dot-chat"))
            from exchange import transmit

            def send_marked(marker, exchange):
                return submit(f"{PROMPT_SOURCE}\n{marker}\n{prompt}")

            output.update(transmit(session, args.dot, getattr(args, "exchange", None), send_marked))
        else:
            output.update(submit(f"{PROMPT_SOURCE}\n{prompt}"))
    elif args.command == "jobs":
        output["jobs"] = live_jobs(session)
    elif args.command == "status":
        info = api("get", path)
        running = session in api("get", "/api/session/active")
        output.update(
            state="running" if running else "idle",
            last_outcome=info.get("outcome"),
            **describe(info),
            **context_usage(path, info),
            queued=[item["id"] for item in api("get", f"{path}/inbox")],
            questions=api("get", f"{path}/form"),
            permissions=api("get", f"{path}/permission"),
        )
    elif args.command == "interrupt":
        output.update(request("post", f"{path}/interrupt"))
    elif args.command == "permission":
        if not re.fullmatch(r"per[\w-]+", args.request):
            parser.error("Expected an OpenCode permission request ID.")
        body = {"decision": args.decision}
        if args.message:
            body["message"] = args.message
        request("post", f"{path}/permission/{args.request}/reply", body)
        output.update(permission=args.request, decision=args.decision)
    elif args.command in ("models", "model"):
        options = model_options(api("get", path))
        if args.command == "models":
            output["models"] = options
        else:
            if args.model not in options:
                parser.error("Model unavailable for this session. Use 'models SESSION' for choices.")
            provider, model_id = args.model.split("/", 1)
            model = {"providerID": provider, "id": model_id}
            if args.variant:
                if args.variant not in options[args.model]:
                    parser.error("Unknown variant for this model. Use 'models SESSION' for choices.")
                model["variant"] = args.variant
            request("post", f"{path}/model", {"model": model})
            output.update(selected_model=model)
    elif args.command == "answer":
        if not re.fullmatch(r"frm_[\w-]+", args.form):
            parser.error("Expected an OpenCode form ID.")
        try:
            answer = json.load(sys.stdin)
        except ValueError as error:
            parser.error(f"Expected a JSON answer map on stdin: {error}")
        if not isinstance(answer, dict):
            parser.error("Expected a JSON object keyed by form field.")
        request("post", f"{path}/form/{args.form}/reply", {"answer": answer})
        output.update(answered=args.form)
    else:
        output.update(read_messages(path, args))
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
