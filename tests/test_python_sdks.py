"""Self-test suite covering all generated Python SDK packages."""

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
    ("epcishook", "EpcisHookClient", "X-EPCISHook-Signature"),
    ("railhook", "RailHookClient", "X-RailHook-Signature"),
    ("dpphook", "DPPHookClient", "X-DPPHook-Signature"),
]

BINARY_SAMPLE = bytes([0x25, 0x50, 0x44, 0x46, 0x2D, 0x31, 0x2E, 0x37, 0x00, 0xFF, 0xFE, 0x80, 0x81, 0xC3, 0x28, 0x29])

for slug, _, _ in SERVICES:
    sys.path.insert(0, str(ROOT / "python" / "packages" / f"isomerica-{slug}" / "src"))


class _RedirectTargetHandler(BaseHTTPRequestHandler):
    saw_auth = False

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        if self.headers.get("Authorization"):
            _RedirectTargetHandler.saw_auth = True
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"leaked":true}')


class _StubHandler(BaseHTTPRequestHandler):
    target_url = ""

    def log_message(self, fmt, *args):
        return

    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": True, "auth": self.headers.get("Authorization", "")}).encode())
            return
        if self.path == "/redirect-cross":
            self.send_response(302)
            self.send_header("Location", _StubHandler.target_url + "/steal")
            self.end_headers()
            return
        if self.path == "/binary.pdf":
            self.send_response(200)
            self.send_header("Content-Type", "application/pdf")
            self.end_headers()
            self.wfile.write(BINARY_SAMPLE)
            return
        if self.path == "/bundle.tar.zst":
            self.send_response(200)
            self.send_header("Content-Type", "application/zstd")
            self.end_headers()
            self.wfile.write(BINARY_SAMPLE)
            return
        if self.path == "/oversize":
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.end_headers()
            self.wfile.write(b"x" * 2048)
            return
        self.send_response(404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "not found"}).encode())


class TestAllPythonSDKs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.target = HTTPServer(("127.0.0.1", 0), _RedirectTargetHandler)
        cls.target_thread = threading.Thread(target=cls.target.serve_forever, daemon=True)
        cls.target_thread.start()
        _StubHandler.target_url = f"http://127.0.0.1:{cls.target.server_address[1]}"

        cls.srv = HTTPServer(("127.0.0.1", 0), _StubHandler)
        cls.base_url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.target.shutdown()
        cls.target.server_close()

    def test_all_packages_client_and_hmac(self):
        secret = "test_signing_secret_value"
        body = b'{"event":"test.ok","amount_cents":1000}'
        now = int(time.time())
        sig = hmac.new(secret.encode(), f"{now}.".encode() + body, hashlib.sha256).hexdigest()
        other_sig = hmac.new(b"previous_secret", f"{now}.".encode() + body, hashlib.sha256).hexdigest()
        raw_zug_sig = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
        want_sha = hashlib.sha256(BINARY_SAMPLE).hexdigest()

        for slug, cls_name, sig_hdr in SERVICES:
            with self.subTest(service=slug):
                mod = importlib.import_module(f"isomerica_{slug}")
                client_cls = getattr(mod, cls_name)
                api_err = getattr(mod, "IsomericaAPIError")
                verify = getattr(mod, "verify_hook_signature")

                if slug == "record88":
                    self.assertEqual(mod.DEFAULT_BASE_URL, "https://record88.dev")

                with self.assertRaises(ValueError):
                    client_cls(api_key="bad\r\nX-Injected: 1", base_url=self.base_url)

                client = client_cls(api_key="demo_key", base_url=self.base_url, max_response_bytes=1024)
                res = client.request("GET", "/healthz")
                self.assertTrue(res["ok"])
                self.assertEqual(res["auth"], "Bearer demo_key")

                # 3xx redirect must NOT be followed or leak Authorization.
                _RedirectTargetHandler.saw_auth = False
                with self.assertRaises(api_err) as rctx:
                    client.request("GET", "/redirect-cross")
                self.assertEqual(rctx.exception.status, 302)
                self.assertFalse(_RedirectTargetHandler.saw_auth)

                # Origin hijack / double-slash / backslash / control chars rejected before network.
                for bad_path in ("@attacker.example/x", "//attacker.example/x", "/ok\\bad", "/bad\r\n"):
                    with self.assertRaises(ValueError):
                        client.request("GET", bad_path)

                # Binary responses preserve exact SHA-256 bytes.
                for bpath in ("/binary.pdf", "/bundle.tar.zst"):
                    raw = client.request("GET", bpath)
                    self.assertIsInstance(raw, bytes)
                    self.assertEqual(hashlib.sha256(raw).hexdigest(), want_sha)
                raw_json = client.request("GET", "/healthz", raw=True)
                self.assertIsInstance(raw_json, bytes)

                # max_response_bytes enforced.
                with self.assertRaises(ValueError):
                    client.request("GET", "/oversize")

                with self.assertRaises(api_err) as ctx:
                    client.request("GET", "/missing")
                self.assertEqual(ctx.exception.status, 404)

                # Valid standard & service-specific header
                self.assertTrue(verify(body, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, now_unix=now))
                self.assertTrue(verify(body, {sig_hdr: f"t={now},v1={sig}"}, secret, now_unix=now))
                # Fallback separate timestamp header
                self.assertTrue(verify(body, {"X-Hook-Signature": f"sha256={sig}", "X-Hook-Timestamp": str(now)}, secret, now_unix=now))
                # ZugHook dual-header: raw-hex X-Zughook-Signature alongside X-Hook-Signature t=...,v1=...
                self.assertTrue(
                    verify(body, {sig_hdr: raw_zug_sig, "X-Hook-Signature": f"t={now},v1={sig}"}, secret, now_unix=now)
                )
                # SpoolHook dual-v1 rotation: matching signature in first or second v1= slot
                self.assertTrue(verify(body, {sig_hdr: f"t={now},v1={sig},v1={other_sig}"}, secret, now_unix=now))
                self.assertTrue(verify(body, {sig_hdr: f"t={now},v1={other_sig},v1={sig}"}, secret, now_unix=now))
                # tolerance_sec=0 enforces exact timestamp match; <0 raises ValueError
                self.assertTrue(verify(body, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, tolerance_sec=0, now_unix=now))
                self.assertFalse(verify(body, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, tolerance_sec=0, now_unix=now + 1))
                with self.assertRaises(ValueError):
                    verify(body, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, tolerance_sec=-1, now_unix=now)
                # Non-integer / leading-zero timestamps rejected
                for bad_ts in ("0123", f"{now}.0", "0x123"):
                    bad_sig = hmac.new(secret.encode(), f"{bad_ts}.".encode() + body, hashlib.sha256).hexdigest()
                    self.assertFalse(verify(body, {"X-Hook-Signature": f"t={bad_ts},v1={bad_sig}"}, secret, now_unix=now))
                # 1-byte tamper rejected
                tampered = body[:-2] + b"9}"
                self.assertFalse(verify(tampered, {"X-Hook-Signature": f"t={now},v1={sig}"}, secret, now_unix=now))
                # Expired timestamp rejected
                self.assertFalse(verify(body, {"X-Hook-Signature": f"t={now - 600},v1={sig}"}, secret, tolerance_sec=300, now_unix=now))

        # Path parameter traversal rejected before network call
        map_mod = importlib.import_module("isomerica_maphook")
        mc = map_mod.MapHookClient(api_key="demo_key", base_url=self.base_url)
        for bad_seg in ("", ".", "..", "../routes/x", "a/b", "a\\b", "a?b", "a#b", "a\x00b"):
            with self.assertRaises(ValueError):
                mc.get_v1_dictionaries_name(bad_seg)

        # Non-/v1/ protocol routes exist on generated SDKs
        self.assertTrue(hasattr(importlib.import_module("isomerica_as2hook").AS2HookClient, "post_as2_station_id"))
        self.assertTrue(hasattr(importlib.import_module("isomerica_cargohook").CargoHookClient, "get_one_record_logistics_objects_id"))
        self.assertTrue(hasattr(importlib.import_module("isomerica_gpshook").GpsHookClient, "get_ingest_osmand"))
        self.assertTrue(hasattr(importlib.import_module("isomerica_record88").Record88Client, "get_well_known_receipt_keys_json"))


if __name__ == "__main__":
    unittest.main()
