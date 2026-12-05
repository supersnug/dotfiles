import io
import json
import subprocess
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import chat


SESSION = "ses_test"
SESSION_PATH = f"/api/session/{SESSION}"
LABEL = "[This message was generated autonomously by an AI agent.]"


def success(data):
    return subprocess.CompletedProcess([], 0, json.dumps({"data": data}))


class BridgeTests(unittest.TestCase):
    def setUp(self):
        mock = patch("chat.subprocess.run")
        self.run_api = mock.start()
        self.addCleanup(mock.stop)

    def cli(self, *args, stdin=""):
        self.out, self.err = io.StringIO(), io.StringIO()
        with (patch("sys.argv", ["chat.py", *args]), patch("sys.stdin", io.StringIO(stdin)),
              redirect_stdout(self.out), redirect_stderr(self.err)):
            chat.main()
        return json.loads(self.out.getvalue())

    def test_jobs_route_and_redaction(self):
        jobs = [
            {"kind": kind, "status": "running", "id": str(i), "sessionID": SESSION,
             "command": "private command", "env": {"key": "secret"}, "output": "private output",
             "title": "private title", "description": "private task"}
            for i, kind in enumerate(("shell", "subagent", "image", "video", "codemode"))
        ]
        self.run_api.return_value = success(jobs)
        result = self.cli("jobs", SESSION)
        self.assertEqual(result, {"session": SESSION, "computer": chat.socket.gethostname(),
                                  "jobs": [{k: row[k] for k in ("kind", "status", "id")} for row in jobs]})
        self.assertEqual(self.err.getvalue(), "")
        self.run_api.assert_called_once()
        args, kwargs = self.run_api.call_args
        cli, api, method, url = args[0]
        self.assertEqual((cli, api, method, urlsplit(url).path),
                         ("opencode", "api", "get", "/api/experimental/job"))
        self.assertEqual(parse_qs(urlsplit(url).query),
                         {"sessionID": [SESSION], "status": ["running"], "descendants": ["false"]})
        self.assertEqual(kwargs["stderr"], subprocess.DEVNULL)
        self.assertEqual(kwargs["stdout"], subprocess.PIPE)

    def test_jobs_empty(self):
        self.run_api.return_value = success([])
        self.assertEqual(self.cli("jobs", SESSION)["jobs"], [])

    def test_jobs_unavailable(self):
        self.run_api.side_effect = [subprocess.CompletedProcess([], 1, "private error"), FileNotFoundError()]
        for _ in range(2):
            with self.assertRaisesRegex(SystemExit, "endpoint unavailable or unsupported") as cm:
                self.cli("jobs", SESSION)
            self.assertNotIn("private", str(cm.exception))
            self.assertEqual(self.out.getvalue() + self.err.getvalue(), "")

    def test_jobs_incompatible_response(self):
        job = {"kind": "shell", "id": "private", "status": "running", "sessionID": SESSION}
        for body in ("private HTML", "{}", '{"data":null}', success([None]).stdout,
                     success([dict(job, sessionID="ses_other")]).stdout,
                     success([dict(job, status="completed")]).stdout):
            self.run_api.return_value = subprocess.CompletedProcess([], 0, body)
            with self.assertRaisesRegex(SystemExit, "incompatible response") as cm:
                self.cli("jobs", SESSION)
            self.assertNotIn("private", str(cm.exception))
            self.assertEqual(self.out.getvalue() + self.err.getvalue(), "")

    def test_jobs_requires_one_valid_session(self):
        for args in ([], ["../other"], [SESSION, "--cancel"]):
            with self.assertRaises(SystemExit):
                self.cli("jobs", *args)
        self.run_api.assert_not_called()

    def test_prompt_routes_strip_only_trailing_line_endings(self):
        project = str(Path(__file__).resolve().parent)
        body = "\n  Review this.\r\nKeep this line.\nAnd these spaces.  "
        for args, delivery, ending, initial_call in (
            (["start", "--project", project], "queue", "\n",
             ["post", "/api/session", "--data", json.dumps({"location": {"directory": project}})]),
            (["send", SESSION], "queue", "\r", ["get", SESSION_PATH]),
            (["send", SESSION, "--steer"], "steer", "\r\n\n\r\n", ["get", SESSION_PATH]),
        ):
            with self.subTest(args=args):
                self.run_api.reset_mock()
                self.run_api.side_effect = [success({"id": SESSION}), success({"id": "msg_test", "delivery": delivery})]
                self.cli(*args, stdin=body + ending)
                initial, submit = [call.args[0] for call in self.run_api.call_args_list]
                self.assertEqual(initial, ["opencode", "api", *initial_call])
                self.assertEqual(submit[:-1], ["opencode", "api", "post", SESSION_PATH + "/prompt", "--data"])
                self.assertEqual(json.loads(submit[-1]), {"text": LABEL + "\n" + body, "delivery": delivery})

    def test_blank_input_still_rejected(self):
        for args in (["start", "--project", "."], ["send", SESSION], ["send", SESSION, "--steer"]):
            with self.assertRaises(SystemExit):
                self.cli(*args, stdin=" \n")
        self.run_api.assert_not_called()

    def test_status_missing_message_tokens_preserves_session_state(self):
        info = {"id": SESSION, "location": {"directory": "."}, "time": {"updated": 1}}
        self.run_api.side_effect = [
            success(info), success([SESSION]), success([{"id": "msg_latest"}]), success([]),
            success([{"id": "inbox1"}]), success([{"id": "form1"}]), success([{"id": "perm1"}]),
        ]
        status = self.cli("status", SESSION)
        self.assertIsNone(status["last_measured_context"])
        self.assertIsNone(status["lifetime_tokens"])
        self.assertIsNone(status["cost_usd"])
        self.assertEqual(status["state"], "running")
        self.assertEqual(status["queued"], ["inbox1"])
        self.assertEqual(status["questions"], [{"id": "form1"}])
        self.assertEqual(status["permissions"], [{"id": "perm1"}])

    def test_older_usage_is_identified_and_uses_its_own_model_limit(self):
        latest_model = {"providerID": "p", "id": "new"}
        old_model = {"providerID": "p", "id": "old"}
        tokens = {"input": 10, "output": 4, "reasoning": 3, "cache": {"read": 2, "write": 1}}
        latest = {"id": "msg_new", "agent": "reviewer", "model": latest_model, "tokens": None}
        older = {"id": "msg_old", "model": old_model, "tokens": tokens}
        first_page = {"data": [latest], "cursor": {"next": "older"}}
        self.run_api.side_effect = [
            subprocess.CompletedProcess([], 0, json.dumps(first_page)),
            success([{"id": "msg_partial", "tokens": {"input": 12}}, older]),
            success([dict(latest_model, limit={"context": 200}), dict(old_model, limit={"context": 100})]),
        ]
        result = chat.context_usage(SESSION_PATH, {"location": {"directory": "."}, "tokens": tokens, "cost": 0})
        measurement = result["last_measured_context"]
        self.assertEqual(measurement["freshness"], "older_assistant")
        self.assertEqual(measurement["message"], "msg_old")
        self.assertEqual(measurement["model"], old_model)
        self.assertEqual(measurement["used_tokens"], 20)
        self.assertEqual(measurement["percent"], 20.0)
        self.assertEqual(result["last_agent"], "reviewer")
        self.assertEqual(result["last_model"], latest_model)
        self.assertEqual(result["lifetime_tokens"], tokens)
        self.assertEqual(result["cost_usd"], 0)

    def test_incomplete_invalid_and_zero_counters_are_not_measurements(self):
        zero = {"input": 0, "output": 0, "reasoning": 0, "cache": {"read": 0, "write": 0}}
        for tokens in (zero, [], None, dict(zero, input=True), dict(zero, input="123"),
                       dict(zero, input=-1, output=10), dict(zero, output=1, cache={"read": 0}),
                       dict(zero, input=1.5), dict(zero, input=3, cache=None)):
            with self.subTest(tokens=tokens):
                self.run_api.side_effect = [success([{"id": "msg", "tokens": tokens}]), success(None)]
                result = chat.context_usage(SESSION_PATH, {"location": {"directory": "."}, "cost": "bad"})
                self.assertIsNone(result["last_measured_context"])
                self.assertIsNone(result["cost_usd"])

    def test_latest_usage_without_reliable_limit_has_no_percent(self):
        model = {"providerID": "p", "id": "a"}
        tokens = {"input": 12, "output": 1, "reasoning": 0, "cache": {"read": 0, "write": 0}}
        for ref, limit in ((None, {"context": 100}), ({"id": []}, {"context": 100}),
                           (model, []), (model, {"context": "100"}), (model, {"context": True}),
                           (model, {"context": 0}), (model, {"context": -1})):
            with self.subTest(ref=ref, limit=limit):
                self.run_api.side_effect = [
                    success([{"id": "msg", "model": ref, "tokens": tokens}]),
                    success([None, dict(model, limit=limit)]),
                ]
                result = chat.context_usage(SESSION_PATH, {"location": {"directory": "."}, "model": model})
                measurement = result["last_measured_context"]
                self.assertEqual(measurement["freshness"], "latest_assistant")
                self.assertEqual(measurement["used_tokens"], 13)
                self.assertIsNone(measurement["percent"])

    def test_form_payload_unchanged(self):
        answer = {"scope": ["unit"], "comment": "a value", "confirm": False}
        self.run_api.return_value = success(None)
        self.cli("answer", SESSION, "frm_test", stdin=json.dumps(answer))
        self.run_api.assert_called_once()
        cmd = self.run_api.call_args.args[0]
        self.assertEqual(cmd[:-1], ["opencode", "api", "post", SESSION_PATH + "/form/frm_test/reply", "--data"])
        self.assertEqual(json.loads(cmd[-1]), {"answer": answer})
