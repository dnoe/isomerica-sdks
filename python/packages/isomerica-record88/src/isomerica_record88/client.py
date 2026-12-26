"""Auto-generated zero-dependency Python client for record88.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://record88.dev'
DEFAULT_MAX_RESPONSE_BYTES = 50 * 1024 * 1024
_CTRL_RE = re.compile(r"[\x00-\x1f\x7f]")
_BINARY_CT_PREFIXES = (
    "application/pdf",
    "application/zstd",
    "application/octet-stream",
    "application/zip",
    "application/gzip",
    "application/x-tar",
    "application/x-zstd",
    "application/x-gzip",
    "image/",
    "audio/",
    "video/",
)


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req: Any, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> None:
        return None


_NO_REDIRECT_OPENER = urllib.request.build_opener(_NoRedirectHandler())


def _encode_path_segment(value: str, name: str = "parameter") -> str:
    s = str(value)
    if (
        not s
        or s in (".", "..")
        or "/" in s
        or "\\" in s
        or "?" in s
        or "#" in s
        or _CTRL_RE.search(s)
    ):
        raise ValueError(f"invalid path segment for {name}")
    return urllib.parse.quote(s, safe="")


def _is_binary_content_type(ct: str) -> bool:
    low = ct.split(";", 1)[0].strip().lower()
    return any(low == p or (p.endswith("/") and low.startswith(p)) for p in _BINARY_CT_PREFIXES)


def _read_bounded(stream: Any, max_bytes: int) -> bytes:
    data = stream.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise ValueError(f"response exceeds max_response_bytes ({max_bytes})")
    return data


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class Record88Client:
    def __init__(
        self,
        api_key: str = "",
        base_url: str = DEFAULT_BASE_URL,
        timeout_sec: float = 30.0,
        max_response_bytes: int = DEFAULT_MAX_RESPONSE_BYTES,
    ) -> None:
        if any(ch in api_key for ch in ("\r", "\n", "\x00")):
            raise ValueError("api_key must not contain CR, LF, or NUL characters")
        cleaned_base = base_url.rstrip("/")
        parsed = urllib.parse.urlsplit(cleaned_base)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError("base_url must be a valid http:// or https:// URL")
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("base_url must not include userinfo, query, or fragment")
        if max_response_bytes <= 0:
            raise ValueError("max_response_bytes must be > 0")
        self.api_key = api_key
        self.base_url = cleaned_base
        self._base_origin = (parsed.scheme.lower(), parsed.netloc.lower())
        self.timeout_sec = timeout_sec
        self.max_response_bytes = int(max_response_bytes)

    def request(
        self,
        method: str,
        path: str,
        query: Optional[Dict[str, Any]] = None,
        body: Any = None,
        headers: Optional[Dict[str, str]] = None,
        raw: bool = False,
    ) -> Any:
        if not isinstance(path, str) or not path.startswith("/") or path.startswith("//") or "\\" in path or _CTRL_RE.search(path):
            raise ValueError("path must be a relative path starting with a single '/'")
        url = self.base_url + path
        parsed = urllib.parse.urlsplit(url)
        if (parsed.scheme.lower(), parsed.netloc.lower()) != self._base_origin or parsed.username or parsed.password:
            raise ValueError("resolved URL origin does not match base_url")
        if query:
            clean = {k: v for k, v in query.items() if v is not None}
            if clean:
                url = url + "?" + urllib.parse.urlencode(clean)
        hdrs = dict(headers or {})
        has_auth = any(k.lower() == "authorization" for k in hdrs)
        data: Optional[bytes] = None
        if body is not None:
            if isinstance(body, (bytes, bytearray)):
                data = bytes(body)
            elif isinstance(body, str):
                data = body.encode("utf-8")
            else:
                if not any(k.lower() == "content-type" for k in hdrs):
                    hdrs["Content-Type"] = "application/json"
                data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method.upper())
        if self.api_key and not has_auth:
            req.add_unredirected_header("Authorization", f"Bearer {self.api_key}")
        try:
            with _NO_REDIRECT_OPENER.open(req, timeout=self.timeout_sec) as resp:
                raw_bytes = _read_bounded(resp, self.max_response_bytes)
                ct = resp.headers.get("Content-Type", "")
                if raw or _is_binary_content_type(ct):
                    return raw_bytes
                if "application/json" in ct.lower():
                    return json.loads(raw_bytes.decode("utf-8"))
                return raw_bytes.decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            err_bytes = _read_bounded(exc, self.max_response_bytes)
            text = err_bytes.decode("utf-8", "replace")
            parsed_err: Any = text
            try:
                parsed_err = json.loads(text)
            except Exception:
                pass
            msg = parsed_err.get("error", f"HTTP {exc.code}") if isinstance(parsed_err, dict) else f"HTTP {exc.code}"
            raise IsomericaAPIError(exc.code, str(msg), parsed_err) from exc

    def get_well_known_receipt_keys_json(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List published Ed25519 proof-of-receipt verification keys"""
        return self.request("GET", f"/.well-known/receipt-keys.json", query=query, body=body, headers=headers, raw=raw)
    def get_healthz(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Liveness probe"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ach_return_codes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List or search standard NACHA ACH return reason codes (R01-R85)"""
        return self.request("GET", f"/v1/ach-return-codes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ach_return_codes_code(self, code: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Look up a NACHA ACH return reason code (e.g., R01)"""
        return self.request("GET", f"/v1/ach-return-codes/{_encode_path_segment(code, 'code')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_baicodes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List all standard 3-digit BAI2 type codes"""
        return self.request("GET", f"/v1/baicodes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_baicodes_code(self, code: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Look up a 3-digit BAI2 type code"""
        return self.request("GET", f"/v1/baicodes/{_encode_path_segment(code, 'code')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to Stripe Checkout for a tier and billing interval (or list plans when tier omitted)"""
        return self.request("GET", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout Session URL for Starter, Treasury, or Platform (monthly or annual)"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session for an active subscription key"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_compile(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Compile and self-audit an outbound ISO 20022 pain.001, Bank Positive Pay, or NACHA ACH wire file"""
        return self.request("POST", f"/v1/compile", query=query, body=body, headers=headers, raw=raw)
    def get_v1_compile_profiles(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List supported pain.001, Positive Pay, and NACHA dialect profiles and field constraints"""
        return self.request("GET", f"/v1/compile/profiles", query=query, body=body, headers=headers, raw=raw)
    def get_v1_isocodes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List or search ISO 20022 status and ExternalStatusReason1Code reject codes"""
        return self.request("GET", f"/v1/isocodes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_isocodes_code(self, code: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Look up an ISO 20022 payment/group status or ExternalStatusReason1Code reject code"""
        return self.request("GET", f"/v1/isocodes/{_encode_path_segment(code, 'code')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_keys_recover(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Initiate two-step self-serve lost API key recovery by subscriber email"""
        return self.request("POST", f"/v1/keys/recover", query=query, body=body, headers=headers, raw=raw)
    def post_v1_keys_recover_confirm(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Confirm lost API key recovery token and rotate active keys"""
        return self.request("POST", f"/v1/keys/recover/confirm", query=query, body=body, headers=headers, raw=raw)
    def post_v1_keys_rotate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate active API key"""
        return self.request("POST", f"/v1/keys/rotate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_keys_sandbox(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a free 256 KiB Sandbox test API key (r88_test_...)"""
        return self.request("POST", f"/v1/keys/sandbox", query=query, body=body, headers=headers, raw=raw)
    def post_v1_lint(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Structural & checksum audit without transaction normalization (BAI2, MT940, camt.052, camt.053, camt.054, pain.002, NACHA, pain.001)"""
        return self.request("POST", f"/v1/lint", query=query, body=body, headers=headers, raw=raw)
    def post_v1_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Parse and reconcile an inbound financial statement"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def post_v1_reconcile_returns(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Reconcile outbound pain.001 or NACHA payments against inbound pain.002, camt.054, or NACHA 799 returns"""
        return self.request("POST", f"/v1/reconcile/returns", query=query, body=body, headers=headers, raw=raw)
    def post_v1_redact(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Checksum- & Mod-97-preserving deterministic PII redaction"""
        return self.request("POST", f"/v1/redact", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_compile(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated 64 KiB sandbox payment & Positive Pay compiler (max 25 items)"""
        return self.request("POST", f"/v1/sandbox/compile", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated 64 KiB sandbox statement parser"""
        return self.request("POST", f"/v1/sandbox/parse", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_reconcile_returns(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated 64 KiB sandbox return reconciliation"""
        return self.request("POST", f"/v1/sandbox/reconcile/returns", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List tenant push-only SFTP inboxes (r88_<slug>)"""
        return self.request("GET", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a push-only SFTP inbox on sftp.record88.dev:22 with optional HMAC webhook delivery"""
        return self.request("POST", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get details for a single SFTP inbox"""
        return self.request("GET", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update SFTP inbox CIDR allowlist, webhook URL/secret, or validation flags"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SFTP inbox immediately revoking active sessions"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_keys(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Attach an SSH public key (max 5 per inbox)"""
        return self.request("POST", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id_keys_key_id(self, inbox_id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an SSH public key immediately"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}/keys/{_encode_path_segment(key_id, 'key_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_rotate_password(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate or disable the high-entropy sftpsec_ fallback password"""
        return self.request("POST", f"/v1/sftp/inboxes/{_encode_path_segment(inbox_id, 'inbox_id')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List tenant Managed SFTP Pull sources and active KMS/HSM quotas"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source backed by a non-extractable Cloud KMS or HSM key"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe and fetch SSH host-key SHA-256 fingerprints before creating a pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect Managed SFTP Pull source status and recent poll runs"""
        return self.request("GET", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update mutable pull source settings or re-enable after billing/key updates"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete pull source and schedule Cloud KMS key destruction"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_pause(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause scheduled polling on a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_poll_now(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger an immediate bounded poll tick (rate-limited 1/min per source)"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_promote_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Test pending KMS key via live SSH auth and promote it on success"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_rotate_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a pending dual-key KMS version for zero-downtime key rotation or SOFTWARE/HSM migration"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(source_id, 'source_id')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_push(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89)"""
        return self.request("POST", f"/v1/sftp/push", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect active API key tier, unified monthly quota usage, and parse/compile counters"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Configure hard monthly spend cap (cents) for the active API key"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
