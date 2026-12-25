"""Auto-generated zero-dependency Python client for record88.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://record88.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class Record88Client:
    def __init__(self, api_key: str = "", base_url: str = DEFAULT_BASE_URL, timeout_sec: float = 30.0) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout_sec = timeout_sec

    def request(
        self,
        method: str,
        path: str,
        query: Optional[Dict[str, Any]] = None,
        body: Any = None,
        headers: Optional[Dict[str, str]] = None,
        raw: bool = False,
    ) -> Any:
        url = self.base_url + path
        if query:
            clean = {k: v for k, v in query.items() if v is not None}
            if clean:
                url = url + "?" + urllib.parse.urlencode(clean)
        hdrs = dict(headers or {})
        if self.api_key and "Authorization" not in hdrs:
            hdrs["Authorization"] = f"Bearer {self.api_key}"
        data: Optional[bytes] = None
        if body is not None:
            if isinstance(body, (bytes, bytearray)):
                data = bytes(body)
            elif isinstance(body, str):
                data = body.encode("utf-8")
            else:
                hdrs.setdefault("Content-Type", "application/json")
                data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
                raw_bytes = resp.read()
                ct = resp.headers.get("Content-Type", "")
                if raw:
                    return raw_bytes.decode("utf-8", "replace")
                if "application/json" in ct:
                    return json.loads(raw_bytes.decode("utf-8"))
                return raw_bytes.decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            err_bytes = exc.read()
            text = err_bytes.decode("utf-8", "replace")
            parsed: Any = text
            try:
                parsed = json.loads(text)
            except Exception:
                pass
            msg = parsed.get("error", f"HTTP {exc.code}") if isinstance(parsed, dict) else f"HTTP {exc.code}"
            raise IsomericaAPIError(exc.code, str(msg), parsed) from exc

    def get_healthz(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Liveness probe"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ach_return_codes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List or search standard NACHA ACH return reason codes (R01-R85)"""
        return self.request("GET", f"/v1/ach-return-codes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ach_return_codes_code(self, code: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Look up a NACHA ACH return reason code (e.g., R01)"""
        return self.request("GET", f"/v1/ach-return-codes/{urllib.parse.quote(str(code), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_baicodes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List all standard 3-digit BAI2 type codes"""
        return self.request("GET", f"/v1/baicodes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_baicodes_code(self, code: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Look up a 3-digit BAI2 type code"""
        return self.request("GET", f"/v1/baicodes/{urllib.parse.quote(str(code), safe='')}", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("GET", f"/v1/isocodes/{urllib.parse.quote(str(code), safe='')}", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("GET", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update SFTP inbox CIDR allowlist, webhook URL/secret, or validation flags"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SFTP inbox immediately revoking active sessions"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_keys(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Attach an SSH public key (max 5 per inbox)"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id_keys_key_id(self, inbox_id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an SSH public key immediately"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/keys/{urllib.parse.quote(str(key_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_rotate_password(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate or disable the high-entropy sftpsec_ fallback password"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("GET", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update mutable pull source settings or re-enable after billing/key updates"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete pull source and schedule Cloud KMS key destruction"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_pause(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause scheduled polling on a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_poll_now(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger an immediate bounded poll tick (rate-limited 1/min per source)"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_promote_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Test pending KMS key via live SSH auth and promote it on success"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_rotate_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a pending dual-key KMS version for zero-downtime key rotation or SOFTWARE/HSM migration"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_push(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89)"""
        return self.request("POST", f"/v1/sftp/push", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect active API key tier, unified monthly quota usage, and parse/compile counters"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Configure hard monthly spend cap (cents) for the active API key"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
