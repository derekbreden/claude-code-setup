"""Transport regressions; all receivers are isolated sockets."""

import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import shlex
import socket
import struct
import tempfile
import threading
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import jsonl2md as relay
from live_relay import (DeliveryError, cloud_envelope, cloud_ids, opencode_service_url,
                        receiver_mode, send_claude, send_cloud, send_codex, send_opencode)
import http.server


def receive(sock):
    def exact(count):
        data = b""
        while len(data) < count:
            part = sock.recv(count - len(data))
            if not part:
                raise EOFError()
            data += part
        return data
    size, = struct.unpack("<I", exact(4))
    return json.loads(exact(size))


def respond(sock, packet):
    body = json.dumps(packet).encode()
    frame = struct.pack("<I", len(body)) + body
    # IPC reads must tolerate both split headers and split bodies.
    for part in (frame[:2], frame[2:7], frame[7:]):
        sock.sendall(part)


@contextlib.contextmanager
def receiver(path, handler):
    errors = []
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as listener:
        listener.bind(str(path))
        os.chmod(path, 0o600)
        listener.listen()
        listener.settimeout(2)

        def run():
            try:
                with listener.accept()[0] as conn:
                    conn.settimeout(2)
                    handler(conn)
            except Exception as exc:
                errors.append(exc)

        worker = threading.Thread(target=run, daemon=True)
        worker.start()
        try:
            yield
        finally:
            worker.join(3)
            if worker.is_alive():
                raise AssertionError("test receiver did not finish")
            if errors:
                raise errors[0]


class LiveRelayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="relay-test-", dir="/tmp")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.thread_id = "target-thread"
        self.requests = []

    @contextlib.contextmanager
    def codex(self, replies, *, owner=True, eof=False, stall=False):
        (self.root / "ipc").mkdir()

        def handle(conn):
            while True:
                try:
                    req = receive(conn)
                except EOFError:
                    return
                method = req["method"]
                self.requests.append(req)
                self.assertEqual(req["type"], "request")
                self.assertNotIn("hostId", req)  # local follower protocol versions
                result = None
                error = None
                if method == "initialize":
                    self.assertEqual(req["version"], 0)
                    self.assertEqual(req["params"], {"clientType": "relay"})
                    result = {"clientId": "assigned-client"}
                else:
                    self.assertEqual(req["sourceClientId"], "assigned-client")
                    self.assertEqual(req["params"]["conversationId"], self.thread_id)
                    if method == "thread-owner-discovery":
                        self.assertEqual(req["params"]["hostId"], "local")
                        self.assertEqual(req["version"], 1)
                        if owner:
                            result = {"supportsUntrustedAppInput": True}
                        else:
                            error = "no-client-found"
                    else:
                        self.assertEqual(req["targetClientId"], "owner-client")
                        expected = 1 if method == "thread-follower-steer-turn" else 2
                        self.assertEqual(req["version"], expected)
                        if stall:
                            time.sleep(0.12)
                            return
                        if eof:
                            conn.sendall(struct.pack("<I", 500) + b'{"partial":')
                            return
                        reply = replies.pop(0)
                        if isinstance(reply, str):
                            error = reply
                        else:
                            result = {"result": reply}
                # A send-only client must not claim ownership of other tasks.
                respond(conn, {"type": "client-discovery-request", "requestId": "probe"})
                self.assertEqual(receive(conn), {"type": "client-discovery-response",
                                                 "requestId": "probe", "response": {"canHandle": False}})
                respond(conn, {"type": "broadcast", "method": "ignored"})
                response = {"type": "response", "requestId": req["requestId"],
                            "method": method, "handledByClientId": "owner-client"}
                if error:
                    response.update(resultType="error", error=error)
                else:
                    response.update(resultType="success", result=result)
                respond(conn, response)

        with receiver(self.root / "ipc/ipc.sock", handle):
            yield

    def send_codex(self):
        return send_codex(self.thread_id, "Agent message from test\n\nHello", str(self.root), timeout=2)

    def test_active_task_is_steered_once(self):
        with self.codex([{"turnId": "active-turn"}]):
            receipt = self.send_codex()
        self.assertEqual(receipt["status"], "steered")
        self.assertEqual(receipt["turnId"], "active-turn")
        self.assertEqual([r["method"] for r in self.requests],
                         ["initialize", "thread-owner-discovery", "thread-follower-steer-turn"])
        request = self.requests[-1]["params"]
        self.assertEqual(request["input"][0]["text"], request["restoreMessage"]["text"])
        self.assertNotIn("serviceTier", request)
        self.assertNotIn("cwd", request["restoreMessage"])

    def test_idle_task_starts_with_saved_settings(self):
        idle = f"Cannot steer conversation {self.thread_id} because its active turn already ended"
        with self.codex([idle, {"turn": {"id": "new-turn"}}]):
            receipt = self.send_codex()
        self.assertEqual(receipt["status"], "started")
        steer = self.requests[-2]["params"]
        start = self.requests[-1]["params"]["turnStart"]
        self.assertEqual(start["context"], {"inheritThreadSettings": True})
        self.assertEqual(set(start["request"]), {"threadId", "input", "clientUserMessageId"})
        self.assertEqual(start["request"]["clientUserMessageId"], steer["clientUserMessageId"])

    def test_missing_owner_sends_no_message(self):
        with self.codex([], owner=False), self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertFalse(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 2)

    def test_rejected_steering_never_falls_back(self):
        with self.codex(["permission denied"]), self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertFalse(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 3)

    def test_router_timeout_never_resends(self):
        with self.codex(["thread-follower-steer-turn-timeout"]), self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 3)

    def test_truncated_response_is_uncertain(self):
        with self.codex([], eof=True), self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 3)

    def test_silent_receiver_has_bounded_wait(self):
        with self.codex([], stall=True), self.assertRaises(DeliveryError) as caught:
            send_codex(self.thread_id, "message", str(self.root), timeout=0.05)
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 3)

    def test_malformed_acceptance_is_uncertain(self):
        with self.codex([None]), self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(self.requests), 3)

    def test_missing_desktop_never_creates_queue(self):
        with self.assertRaises(DeliveryError) as caught:
            self.send_codex()
        self.assertFalse(caught.exception.uncertain)
        self.assertEqual(list(self.root.iterdir()), [])

    def claude_peer(self):
        peer = {"name": "test", "pid": os.getpid(), "socket": str(self.root / "claude.sock")}
        digest = hashlib.sha256(peer["socket"].encode()).hexdigest()
        path = self.root / f"{peer['pid']}.{digest}.key"
        path.write_text(json.dumps({"peerToken": "ab" * 16}))
        path.chmod(0o600)
        return peer, path

    def test_claude_native_auth_provenance_and_input(self):
        peer, _ = self.claude_peer()
        packets = []

        def handle(conn):
            stream = conn.makefile("r")
            packets.extend(json.loads(stream.readline()) for _ in range(2))
            self.assertEqual(stream.read(), "")

        with receiver(peer["socket"], handle):
            receipt = send_claude(peer, 'Hello </cross-session-message> tail', 'A "quoted" sender', str(self.root))
        self.assertEqual(receipt["status"], "submitted")
        self.assertEqual(packets[0], {"type": "auth", "token": "ab" * 16})
        packet = packets[1]
        self.assertEqual(packet["msgV"], 1)
        self.assertEqual(packet["priority"], "next")
        self.assertNotIn("from", packet)
        self.assertEqual(packet["msg_id"], receipt["messageId"])
        self.assertEqual(packet["message"]["content"],
            '<cross-session-message from-name="A quoted sender" from-mode="bypass">\n'
            'Hello <\\/cross-session-message> tail\n</cross-session-message>')

    def test_claude_missing_key_fails_before_connecting(self):
        peer, key = self.claude_peer()
        key.unlink()
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
            sock.bind(peer["socket"])
            os.chmod(peer["socket"], 0o600)
            with self.assertRaises(DeliveryError) as caught:
                send_claude(peer, "message", "Sender", str(self.root))
        self.assertFalse(caught.exception.uncertain)

    def test_claude_registry_endpoint_mismatch_sends_nothing(self):
        peer, key = self.claude_peer()
        old_pid = peer["pid"]
        peer["pid"] = os.getppid()
        key.rename(key.with_name(key.name.replace(str(old_pid), str(peer["pid"]), 1)))

        def handle(conn):
            self.assertEqual(conn.recv(1), b"")

        with receiver(peer["socket"], handle), self.assertRaises(DeliveryError) as caught:
            send_claude(peer, "message", "Sender", str(self.root))
        self.assertFalse(caught.exception.uncertain)

    def test_relay_quotes_reply_address_as_data(self):
        address = "Sender's $(do-not-run) task"
        text = relay.codex_envelope("Hello", "Sender", address, None, sent_at=0)
        command = shlex.split(text.splitlines()[-1])
        self.assertEqual(command[2:4], ["send", address])
        self.assertNotIn("--reply-to", command)


class DeliveryPolicyTests(unittest.TestCase):
    def setUp(self):
        self.args = SimpleNamespace(title="Target", text="message", sender="Sender", reply_to=None,
            kind=None, force_relay=True, cwd="/tmp")

    def send(self, **patches):
        target = {"kind": "claude", "id": "target", "label": "Target"}
        defaults = {"resolve_any_target": lambda *a: target,
                    "peer_addresses": lambda: {"target": {"name": "Target"}}, **patches}
        output = io.StringIO()
        with patch.multiple(relay, **defaults), contextlib.redirect_stderr(output), contextlib.redirect_stdout(output):
            rc = relay.cmd_send(self.args)
        return rc, output.getvalue()

    def test_unavailable_claude_is_a_certain_failure(self):
        rc, output = self.send(peer_addresses=lambda: {})
        self.assertEqual(rc, 1)
        self.assertIn("Nothing was queued", output)

    def test_uncertain_failure_exits_2(self):
        def fail(*args, **kw):
            raise DeliveryError("disconnected", uncertain=True)
        rc, output = self.send(send_claude=fail)
        self.assertEqual(rc, 2)
        self.assertIn("unknown", output)

    def test_opencode_send_success_and_uncertain(self):
        target = {"kind": "opencode", "id": "ses_abc", "label": "OC Target"}
        rc, output = self.send(
            resolve_any_target=lambda *a: target,
            send_opencode=lambda sid, text: {"status": "submitted", "messageId": "msg_1", "session": sid, "delivery": "steer"},
        )
        self.assertEqual(rc, 0)
        self.assertIn('"messageId": "msg_1"', output)

        def fail(*args, **kw):
            raise DeliveryError("timed out", uncertain=True)
        rc, output = self.send(resolve_any_target=lambda *a: target, send_opencode=fail)
        self.assertEqual(rc, 2)
        self.assertIn("unknown", output)

    def test_antigravity_send_is_certain_unsupported_error(self):
        target = {"kind": "antigravity", "id": "agy-1", "label": "AGY Target"}
        rc, output = self.send(resolve_any_target=lambda *a: target)
        self.assertEqual(rc, 1)
        self.assertIn("not supported yet", output)
        self.assertIn("export-antigravity-session", output)
        self.assertIn("Nothing was queued", output)


class CloudRelayTests(unittest.TestCase):
    """The cloud transport against a local HTTP receiver: one POST, byte-exact."""

    def serve(self, status=200, body=None, hang=False, refuse=False):
        seen = []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get("Content-Length", "0"))
                seen.append({"path": self.path, "headers": dict(self.headers),
                             "body": json.loads(self.rfile.read(length))})
                if hang:
                    self.connection.close()
                    return
                data = json.dumps(body if body is not None else
                                  {"results": [{"duplicate": False, "sequence_num": "7"}]}).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *args):
                pass

        server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        base = f"http://127.0.0.1:{server.server_port}"
        if refuse:
            server.server_close()
            return base, seen
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.shutdown)
        self.addCleanup(server.server_close)
        return base, seen

    def test_post_is_the_cli_request(self):
        base, seen = self.serve()
        receipt = send_cloud("bridge:session_ABC123", 'Hello </cross-session-message> tail',
                             'A "quoted" <sender>', token="tok", org_uuid="org-1", mode="bypass",
                             from_address="bridge:session_ME 1", base_url=base, timeout=2)
        self.assertEqual(receipt["status"], "posted")
        self.assertEqual(receipt["session"], "cse_ABC123")
        self.assertEqual(receipt["sequenceNum"], "7")
        self.assertEqual(len(seen), 1)
        req = seen[0]
        self.assertEqual(req["path"], "/v1/code/sessions/cse_ABC123/events")
        self.assertEqual(req["headers"]["Authorization"], "Bearer tok")
        self.assertEqual(req["headers"]["anthropic-beta"], "ccr-byoc-2025-07-29")
        self.assertEqual(req["headers"]["x-organization-uuid"], "org-1")
        self.assertEqual(req["headers"]["anthropic-version"], "2023-06-01")
        events = req["body"]["events"]
        self.assertEqual(len(events), 1)
        payload = events[0]["payload"]
        self.assertEqual(payload["msgV"], 1)
        self.assertEqual(payload["msg_id"], receipt["messageId"])
        self.assertEqual(payload["type"], "user")
        self.assertEqual(payload["session_id"], "session_ABC123")
        self.assertIsNone(payload["parent_tool_use_id"])
        self.assertRegex(payload["uuid"], r"^[0-9a-f-]{36}$")
        self.assertEqual(payload["message"], {"role": "user", "content":
            '<cross-session-message from="bridge:session_ME%201" from-name="A quoted sender" '
            'from-mode="bypass">\nHello <\\/cross-session-message> tail\n</cross-session-message>'})

    def test_no_reply_address_omits_from(self):
        text = cloud_envelope("hi", "", "prompting")
        self.assertEqual(text, '<cross-session-message from-mode="prompting">\nhi\n</cross-session-message>')
        with self.assertRaises(ValueError):
            cloud_envelope("hi", "x", "yolo")

    def test_id_spellings(self):
        for spelling in ("cse_Ab9", "session_Ab9", "bridge:session_Ab9"):
            self.assertEqual(cloud_ids(spelling), ("cse_Ab9", "session_Ab9"))
        for bad in ("Ab9", "uds:/tmp/x.sock", "cse_", "cse_a b"):
            with self.assertRaises(ValueError):
                cloud_ids(bad)

    def test_server_refusal_is_certain(self):
        base, seen = self.serve(status=404, body={"error": {"message": "no such session"}})
        with self.assertRaises(DeliveryError) as caught:
            send_cloud("cse_X", "m", "s", token="tok", org_uuid="o", base_url=base, timeout=2)
        self.assertFalse(caught.exception.uncertain)
        self.assertIn("no such cloud session", str(caught.exception))
        self.assertEqual(len(seen), 1)

    def test_auth_refusal_names_the_grant(self):
        base, _ = self.serve(status=401, body={"error": {"message": "bad token"}})
        with self.assertRaises(DeliveryError) as caught:
            send_cloud("cse_X", "m", "s", token="tok", org_uuid="o", base_url=base, timeout=2)
        self.assertFalse(caught.exception.uncertain)
        self.assertIn("claude auth login", str(caught.exception))

    def test_dropped_connection_after_post_is_uncertain(self):
        base, seen = self.serve(hang=True)
        with self.assertRaises(DeliveryError) as caught:
            send_cloud("cse_X", "m", "s", token="tok", org_uuid="o", base_url=base, timeout=2)
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(seen), 1)

    def test_refused_connection_is_certain(self):
        base, seen = self.serve(refuse=True)
        with self.assertRaises(DeliveryError) as caught:
            send_cloud("cse_X", "m", "s", token="tok", org_uuid="o", base_url=base, timeout=2)
        self.assertFalse(caught.exception.uncertain)
        self.assertEqual(seen, [])

    def test_missing_grant_sends_nothing(self):
        base, seen = self.serve()
        with self.assertRaises(DeliveryError):
            send_cloud("cse_X", "m", "s", token="", org_uuid="o", base_url=base, timeout=2)
        self.assertEqual(seen, [])

    def test_desktop_grant_selection(self):
        key = lambda client, scopes: f"acct:A|{client}:org-9:https://api.anthropic.com:{scopes}"
        now = 1_000_000
        cache = {
            key("9d1c250a-e61b-44d9-88ed-5944d1962f5e", "user:inference user:profile"):
                {"token": "no-sessions-scope", "expiresAt": now + 10_000_000},
            key("9d1c250a-e61b-44d9-88ed-5944d1962f5e",
                "user:inference user:file_upload user:profile user:sessions:claude_code"):
                {"token": "fresh", "expiresAt": now + 3_600_000},
            key("other-client", "user:sessions:claude_code"):
                {"token": "other-client", "expiresAt": now + 9_000_000},
            key("9d1c250a-e61b-44d9-88ed-5944d1962f5e", "user:sessions:claude_code"):
                {"token": "expired", "expiresAt": now + 30_000},
        }
        grant = relay.pick_desktop_grant(cache, now)
        self.assertEqual(grant, {"token": "fresh", "expiresAt": now + 3_600_000, "org": "org-9"})
        self.assertIsNone(relay.pick_desktop_grant(cache, now + 3_600_000))
        self.assertIsNone(relay.pick_desktop_grant({}, now))
        self.assertEqual(relay.grant_key_fields("garbage"), (None, None, ()))


class ReceiverClassTests(unittest.TestCase):
    """The class a receiver holds a message against, and what a send asserts."""

    def test_only_bypass_permissions_is_the_bypass_class(self):
        self.assertEqual(receiver_mode({"session_context": {"permission_mode": "bypassPermissions"}}), "bypass")
        for mode in ("auto", "acceptEdits", "default", "plan"):
            self.assertEqual(receiver_mode({"session_context": {"permission_mode": mode}}), "prompting", mode)
        self.assertEqual(receiver_mode({"permission_mode": "auto"}), "prompting")

    def test_a_record_without_a_mode(self):
        self.assertEqual(receiver_mode({"environment_kind": "anthropic_cloud"}), "prompting")
        self.assertEqual(receiver_mode({"environment_kind": "bridge"}), "bypass")
        self.assertEqual(receiver_mode({}), "bypass")
        self.assertEqual(receiver_mode(None), "bypass")

    def test_envelope_modes(self):
        self.assertIn('from-mode="prompting"', cloud_envelope("x", "S", "prompting"))
        with self.assertRaises(ValueError):
            cloud_envelope("x", "S", "auto")


class OpenCodeRelayTests(unittest.TestCase):
    """OpenCode live delivery against an isolated fake opencode-cli script."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="oc-relay-test-", dir="/tmp")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.log = self.root / "calls.jsonl"

    def make_cli(self, *, status_rc=0, status_out="http://127.0.0.1:49374\n",
                 api_rc=0, api_out="", api_err="", api_sleep=0.0):
        script = self.root / "fake-opencode-cli"
        cfg = json.dumps({
            "log": str(self.log),
            "status_rc": status_rc,
            "status_out": status_out,
            "api_rc": api_rc,
            "api_out": api_out,
            "api_err": api_err,
            "api_sleep": api_sleep,
        })
        script.write_text(
            "#!/usr/bin/env python3\n"
            "import json, sys, time\n"
            f"cfg = json.loads({cfg!r})\n"
            "with open(cfg['log'], 'a') as fh:\n"
            "    fh.write(json.dumps(sys.argv[1:]) + '\\n')\n"
            "if sys.argv[1:3] == ['service', 'status']:\n"
            "    sys.stdout.write(cfg['status_out'])\n"
            "    sys.exit(cfg['status_rc'])\n"
            "if cfg['api_sleep']:\n"
            "    time.sleep(cfg['api_sleep'])\n"
            "sys.stdout.write(cfg['api_out'])\n"
            "sys.stderr.write(cfg['api_err'])\n"
            "sys.exit(cfg['api_rc'])\n"
        )
        script.chmod(0o755)
        return str(script)

    def calls(self):
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text().splitlines() if line.strip()]

    def test_submits_steer_prompt_to_running_service(self):
        reply = json.dumps({"data": {"id": "msg_01abc", "sessionID": "ses_xyz", "delivery": "steer"}})
        cli = self.make_cli(api_out=reply)
        self.assertEqual(opencode_service_url(cli), "http://127.0.0.1:49374")
        receipt = send_opencode("ses_xyz", "Agent message from test\n\nHi", cli=cli, timeout=2)
        self.assertEqual(receipt, {
            "status": "submitted",
            "messageId": "msg_01abc",
            "session": "ses_xyz",
            "delivery": "steer",
        })
        api_call = self.calls()[-1]
        self.assertEqual(api_call[:4], ["api", "session.prompt", "--param", "sessionID=ses_xyz"])
        self.assertEqual(api_call[4], "-d")
        self.assertEqual(json.loads(api_call[5]), {"text": "Agent message from test\n\nHi", "delivery": "steer"})

    def test_stopped_service_never_calls_api_or_starts_server(self):
        cli = self.make_cli(status_rc=1, status_out="")
        with self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_xyz", "Hi", cli=cli, timeout=2)
        self.assertFalse(caught.exception.uncertain)
        self.assertEqual(self.calls(), [["service", "status"]])

    def test_404_not_found_is_certain_failure(self):
        cli = self.make_cli(
            api_rc=1,
            api_out='{"_tag":"SessionNotFoundError","message":"Session not found: ses_missing"}\n',
            api_err="HTTP 404 Not Found\n",
        )
        with self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_missing", "Hi", cli=cli, timeout=2)
        self.assertFalse(caught.exception.uncertain)
        self.assertIn("Session not found: ses_missing", str(caught.exception))

    def test_500_server_error_is_uncertain(self):
        cli = self.make_cli(api_rc=1, api_err="HTTP 502 Bad Gateway\n")
        with self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_xyz", "Hi", cli=cli, timeout=2)
        self.assertTrue(caught.exception.uncertain)

    def test_timeout_after_launch_is_uncertain(self):
        cli = self.make_cli(api_sleep=0.8)
        with self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_xyz", "Hi", cli=cli, timeout=0.3)
        self.assertTrue(caught.exception.uncertain)
        self.assertEqual(len(self.calls()), 2)

    def test_malformed_or_missing_id_response_is_uncertain(self):
        cli = self.make_cli(api_out='{"data": {}}')
        with self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_xyz", "Hi", cli=cli, timeout=2)
        self.assertTrue(caught.exception.uncertain)

    def test_missing_cli_is_certain_failure(self):
        with patch.dict(os.environ, {"OPENCODE_CLI": ""}, clear=False), \
                patch("live_relay.OPENCODE_CLI_CANDIDATES", ()), \
                patch("live_relay.shutil.which", return_value=None), \
                self.assertRaises(DeliveryError) as caught:
            send_opencode("ses_xyz", "Hi", timeout=2)
        self.assertFalse(caught.exception.uncertain)


if __name__ == "__main__":
    unittest.main()
