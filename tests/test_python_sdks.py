"""Self-test suite covering all 15 generated Python SDK packages."""

from __future__ import annotations

import hashlib
import hmac
import importlib
import json
import sys
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SERVICES = [
    ("record88", "Record88Client", "X-Record88-Signature"),
    ("zughook", "ZugHookClient", "X-ZugHook-Signature"),
    ("as2hook", "AS2HookClient", "X-AS2Hook-Signature"),
    ("x12hook", "X12HookClient", "X-X12Hook-Signature"),
    ("cargohook", "CargoHookClient", "X-CargoHook-Signature"),
    ("edifacthook", "EdifactHookClient", "X-EdifactHook-Signature"),
    ("gpshook", "GpsHookClient", "X-GpsHook-Signature"),
    ("ledeshook", "LedesHookClient", "X-LedesHook-Signature"),
    ("ocpphook", "OcppHookClient", "X-OcppHook-Signature"),
    ("cxmlhook", "CxmlHookClient", "X-CxmlHook-Signature"),
    ("xerhook", "XerHookClient", "X-XerHook-Signature"),
    ("spoolhook", "SpoolHookClient", "X-SpoolHook-Signature"),
    ("sievehook", "SieveHookClient", "X-SieveHook-Signature"),
    ("maphook", "MapHookClient", "X-MapHook-Signature"),
    ("joinhook", "JoinHookClient", "X-JoinHook-Signature"),
]

for slug, _, _ in SERVICES:
    sys.path.insert(0, str(ROOT / "python" / "packages" / f"isomerica-{slug}" / "src"))


class _StubHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": True, "auth": self.headers.get("Authorization", "")}).encode())
            return
        self.send_response(404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "not found"}).encode())


class TestAllPythonSDKs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), _StubHandler)
        cls.base_url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def test_all_15_packages_client_and_hmac(self):
        secret = "test_signing_secret_value"
        body = b'{"event":"test.ok","amount_cents":1000}'
        now = int(time.time())
        sig = hmac.new(secret.encode(), f"{now}.".encode() + body, hashlib.sha256).hexdigest()

        for slug, cls_name, sig_hdr in SERVICES:
            with self.subTest(service=slug):
                mod = importlib.import_module(f"isomerica_{slug}")
                client_cls = getattr(mod, cls_name)
                api_err = getattr(mod, "IsomericaAPIError")
                verify = getattr(mod, "verify_hook_signature")

                client = client_cls(api_key="demo_key", base_url=self.base_url)
                res = client.request("GET", "/healthz")
                self.assertTrue(res["ok"])
                self.assertEqual(res["auth"], "Bearer demo_key")

                with self.assertRaises(api_err) as ctx:
                    client.request("GET", "/missing")
                self.assertEqual(ctx.exception.status, 404)

                # Valid standard & service-specific header
                self.assertTrue(verify(body, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, now_unix=now))
                self.assertTrue(verify(body, {sig_hdr: f"t={now},v1={sig}"}, secret, now_unix=now))
                # Fallback separate timestamp header
                self.assertTrue(verify(body, {"X-Hook-Signature": f"sha256={sig}", "X-Hook-Timestamp": str(now)}, secret, now_unix=now))
                # 1-byte tamper rejected
                tampered = body[:-2] + b"9}"
                self.assertFalse(verify(tampered, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, now_unix=now))
                # Expired timestamp rejected
                self.assertFalse(verify(body, {"X-Hook-Signature": f"t={now - 600},v1={sig}"}, secret, tolerance_sec=300, now_unix=now))


if __name__ == "__main__":
    unittest.main()
