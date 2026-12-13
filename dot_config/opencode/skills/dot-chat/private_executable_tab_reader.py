#!/usr/bin/env python3
"""Local, on-demand relay for the user-shared Dot tab. No transcript is stored."""

import fcntl
import json
import os
from pathlib import Path
import select
import socket
import struct
import sys


DIRECTORY = Path(os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}") / "opencode-dot"
ADDRESS = DIRECTORY / "reader.sock"
MAX_PAGE = 32 * 1024 * 1024
HEADER = struct.Struct("=I")


def send_frame(stream, value):
    body = json.dumps(value, ensure_ascii=False).encode()
    stream.write(HEADER.pack(len(body)))
    stream.write(body)
    stream.flush()


def recv_frame(stream, maximum):
    header = stream.read(HEADER.size)
    if len(header) != HEADER.size:
        raise EOFError
    size, = HEADER.unpack(header)
    if size > maximum:
        raise ValueError("Reader page too large. Retry with a smaller --limit.")
    data = stream.read(size)
    if len(data) != size:
        raise EOFError
    return json.loads(data)


def history(limit, before, replies, expected_url=None):
    with socket.socket(socket.AF_UNIX) as client:
        client.settimeout(12)
        try:
            client.connect(str(ADDRESS))
        except (FileNotFoundError, ConnectionRefusedError):
            raise SystemExit("No Dot tab is shared. Open Dot in LibreWolf and click "
                             "'Share this Dot tab with OpenCode'.")
        try:
            with client.makefile("rwb") as stream:
                send_frame(stream, {"type": "history", "limit": limit, "before": before,
                                    "replies": replies, "expectedURL": expected_url})
                result = recv_frame(stream, MAX_PAGE)
        except (EOFError, OSError, ValueError) as exc:
            raise SystemExit("Shared tab disconnected or unreadable. Check sharing and page size.") from exc
    if "error" in result:
        raise SystemExit(result["error"])
    return result


def run_host():
    os.umask(0o077)
    DIRECTORY.mkdir(mode=0o700, exist_ok=True)
    with (DIRECTORY / "reader.lock").open("a") as lock, socket.socket(socket.AF_UNIX) as listener:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        ADDRESS.unlink(missing_ok=True)
        listener.bind(str(ADDRESS))
        try:
            listener.listen(4)
            send_frame(sys.stdout.buffer, {"type": "ready"})
            while True:
                ready, _, _ = select.select([listener, sys.stdin.buffer], [], [])
                if sys.stdin.buffer in ready:
                    return  # Browser disconnected. No unsolicited transcript updates.
                client, _ = listener.accept()
                with client, client.makefile("rwb") as stream:
                    client.settimeout(5)
                    try:
                        req = recv_frame(stream, 8192)
                        if not isinstance(req, dict) or req.get("type") != "history" or type(req.get("limit")) is not int or req["limit"] < 1:
                            raise ValueError("Expected a history request with a positive page size.")
                    except (OSError, EOFError, ValueError):
                        continue
                    send_frame(sys.stdout.buffer, req)
                    if not select.select([sys.stdin.buffer], [], [], 10)[0]:
                        return  # Never deliver a late browser response to a subsequent caller.
                    result = recv_frame(sys.stdin.buffer, MAX_PAGE)
                    try:
                        send_frame(stream, result)
                    except OSError:
                        pass  # The CLI stopped reading; this response is consumed.
        finally:
            ADDRESS.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        run_host()
    except (BlockingIOError, BrokenPipeError, EOFError):
        pass
