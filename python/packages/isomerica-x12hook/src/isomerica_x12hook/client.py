"""Auto-generated zero-dependency Python client for x12hook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.x12hook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class X12HookClient:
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
        """Liveness health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_ack(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Synthesize standalone 997 or 999 Functional Acknowledgment (0 billable units)"""
        return self.request("POST", f"/v1/ack", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_rotate_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate the authenticated tenant's API key and revoke prior keys"""
        return self.request("POST", f"/v1/auth/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request a free 100-set/mo sandbox API key"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to a Stripe Checkout Session (?plan=metered_pro|platform_oem&interval=monthly|annual) or return JSON"""
        return self.request("GET", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout Session for Metered Pro ($39/mo or $390/yr) or Platform / OEM ($199/mo or $1,990/yr)"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session (returns JSON or 303 redirect when ?redirect=true)"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session for the authenticated tenant"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal_email(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send a Stripe Billing Portal recovery link to an active paid account email (anti-enumeration)"""
        return self.request("POST", f"/v1/billing/portal-email", query=query, body=body, headers=headers, raw=raw)
    def get_v1_certifications(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List self-serve trading partner certification links"""
        return self.request("GET", f"/v1/certifications", query=query, body=body, headers=headers, raw=raw)
    def post_v1_certifications(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a time-limited self-serve trading partner certification link (/s/cert_<token>)"""
        return self.request("POST", f"/v1/certifications", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_certifications_cert_id(self, cert_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a trading partner certification link immediately"""
        return self.request("DELETE", f"/v1/certifications/{urllib.parse.quote(str(cert_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated loopback inspector (32 KB max, 20 req/min/IP, 0 units)"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_labels(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated sandbox generator for 4x6 GS1-128 ZPL/PDF shipping labels (0 units billed)"""
        return self.request("POST", f"/v1/demo/labels", query=query, body=body, headers=headers, raw=raw)
    def post_v1_generate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate deterministic raw X12 from canonical JSON"""
        return self.request("POST", f"/v1/generate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_labels(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate 4x6 GS1-128 / UCC-128 ZPL or pure-Go PDF shipping labels from an X12 856 ASN"""
        return self.request("POST", f"/v1/labels", query=query, body=body, headers=headers, raw=raw)
    def post_v1_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Parse raw X12 interchange into domain-normalized JSON + optional 997/999 Ack"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List push-only SFTP intake inboxes for the authenticated paid tenant"""
        return self.request("GET", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a push-only SFTP intake inbox (x12_<slug>) on sftp.x12hook.dev"""
        return self.request("POST", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a single SFTP intake inbox"""
        return self.request("GET", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update webhook URL, error_webhook_url, ack_mode (997/999), strict mode, allowed_cidrs, or disabled state"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SFTP intake inbox and release its x12_<slug> username"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_keys(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Attach an authorized SSH public key (Ed25519, ECDSA P-256/384/521, or RSA >= 2048)"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id_keys_key_id(self, id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke and delete an SSH public key from an SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/keys/{urllib.parse.quote(str(key_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_rotate_password(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate the SFTP inbox password and invalidate prior password sessions"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List tenant Managed SFTP Pull sources and KMS/HSM quotas"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source backed by Cloud KMS or FIPS 140-2 L3 HSM"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe and fetch SSH host-key fingerprints for Managed SFTP Pull pinning"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect Managed SFTP Pull source and recent poll runs"""
        return self.request("GET", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update mutable Managed SFTP Pull source settings"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete Managed SFTP Pull source and schedule Cloud KMS key destruction"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_pause(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause or resume polling for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_poll_now(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger an immediate on-demand poll for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_promote_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote the pending rotated SSH key version to primary"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_rotate_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate a pending SSH key version for zero-downtime key rotation"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_push(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89)"""
        return self.request("POST", f"/v1/sftp/push", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive signed Stripe billing and subscription webhook events"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Return live period usage, hard spend cap, and estimated monthly invoice"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update hard_spend_cap_cents (min 3900 for metered_pro, 19900 for platform_oem, 0 for edi_suite, or null) and alert_webhook_url"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
