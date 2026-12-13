"""Ask the main Dot for context and browse its signed-in, user-visible chat."""

import argparse
import json
import os
import socket
import subprocess
import sys

import browser
import tab_reader
from exchange import ACTIONS, LABEL, reconcile, session_file, transmit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    binding = commands.add_parser("bind", help="Register a Dot URL selected by the user")
    binding.add_argument("url", nargs="?", help="Omit for interactive sign-in and Dot selection")
    binding.add_argument("--thread", default="main")
    commands.add_parser("threads", help="List bound Dot conversations on this computer")
    read = commands.add_parser("history", help="Read a chronological page of visible Dot messages")
    read.add_argument("--thread", help="Require this previously bound Dot conversation")
    read.add_argument("--chromium", action="store_true", help="Explicitly use the separate Chromium profile")
    read.add_argument("--limit", type=int, default=12)
    read.add_argument("--before", help="older_cursor from the previous page")
    read.add_argument("--replies", action="store_true")
    for command in ("state", "resolve", *ACTIONS):
        sub = commands.add_parser(command)
        sub.add_argument("--session", default=os.environ.get("OPENCODE_SESSION_ID"))
        if command in ACTIONS and command != "open":
            sub.add_argument("exchange")
        if command == "resolve":
            sub.add_argument("event")
            sub.add_argument("decision", choices=["sent", "not-sent"])
    args = parser.parse_args()
    if args.command == "bind":
        browser.bind(args.thread, args.url)
        return {"bound": args.thread}
    threads = browser.threads()
    if args.command == "threads":
        return {"threads": threads}
    if args.command == "history":
        if args.limit < 1:
            parser.error("Use a positive page size.")
        if not args.chromium:
            if args.thread and args.thread not in threads:
                parser.error("Unknown bound thread. Omit --thread to read the explicitly shared Dot tab.")
            return tab_reader.history(args.limit, args.before, args.replies, threads.get(args.thread))
        url = threads.get(args.thread or "main")
        if not url:
            parser.error("This Dot conversation has not been bound. Run setup.sh on this computer.")
        with browser.page(url) as driver:
            return browser.history(driver, url, args.limit, args.before, args.replies)

    if not args.session:
        parser.error("Run from the OpenCode session or provide --session.")
    with session_file(args.session) as (_, state):
        if args.command == "state":
            return state or {"phase": "ended"}
    if args.command == "resolve":
        return reconcile(args.session, args.event, args.decision == "sent")
    session = json.loads(subprocess.check_output(
        ["opencode", "api", "get", "/api/session/" + args.session], text=True
    ))["data"]
    if session.get("parentID"):
        parser.error("Only a main OpenCode session can receive replies. Ask the parent to contact Dot.")
    url = threads.get("main")
    if not url:
        parser.error("Main Dot is not connected. Run setup.sh on this computer.")
    body = sys.stdin.read().rstrip("\r\n")
    if not body.strip():
        parser.error("Give the context question, reply, or transition note on stdin.")
    with browser.page(url) as driver:
        editor = browser.prepare(driver, url)

        def deliver(marker, exchange):
            route = (f"From OpenCode on {socket.gethostname()}, main session {args.session}. "
                     f"For a reply, use the opencode-chat skill on that computer: "
                     f"send {args.session} --dot reply --exchange {exchange}.")
            if args.command in ("pause", "end"):
                route = (f"OpenCode on {socket.gethostname()}, session {args.session}, "
                         f"has marked this exchange {args.command}. No reply requested.")
            browser.submit(driver, url, editor, f"{LABEL}\n{marker}\n{route}\n\n{body}", marker)
            return {"delivery": "visible in main Dot chat"}

        return transmit(args.session, args.command, getattr(args, "exchange", None), deliver)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2))
    except browser.TimeoutException:
        sys.exit("Timed out waiting for the bound Dot conversation or a visible receipt. "
                 "Check sign-in, the selected page and exchange state before retrying.")
    except browser.WebDriverException as exc:
        sys.exit(f"Browser error ({type(exc).__name__}). Close the setup browser, check the "
                 "profile and binding, and inspect exchange state before retrying.")
