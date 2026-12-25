"""Auto-generated zero-dependency Python client for zughook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://zughook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class ZugHookClient:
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
        """Liveness and KoSIT sidecar health status"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_magic_link(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request a one-time portal login magic link via email"""
        return self.request("POST", f"/v1/auth/magic-link", query=query, body=body, headers=headers, raw=raw)
    def get_v1_auth_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Render the CSRF-safe magic-link sign-in confirmation page"""
        return self.request("GET", f"/v1/auth/verify", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Consume a magic-link token and issue an HttpOnly zh_session cookie"""
        return self.request("POST", f"/v1/auth/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to Stripe Checkout for a paid plan"""
        return self.request("GET", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout URL (JSON) or redirect (form POST)"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to the Stripe Customer Billing Portal"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Customer Billing Portal URL (JSON) or redirect (form POST)"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive ZugHook Stripe subscription and billing lifecycle webhooks"""
        return self.request("POST", f"/v1/billing/stripe-webhook", query=query, body=body, headers=headers, raw=raw)
    def post_v1_export_datev(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0 for an authenticated tenant"""
        return self.request("POST", f"/v1/export/datev", query=query, body=body, headers=headers, raw=raw)
    def post_v1_hooks_stripe_endpoint_id(self, endpoint_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Ingest signed Stripe invoice or credit note webhook events for a tenant endpoint"""
        return self.request("POST", f"/v1/hooks/stripe/{urllib.parse.quote(str(endpoint_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_hooks_provider_endpoint_id(self, provider: str, endpoint_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Ingest signed non-Stripe billing webhooks (paddle, chargebee, shopify, xero, quickbooks) for a tenant endpoint"""
        return self.request("POST", f"/v1/hooks/{urllib.parse.quote(str(provider), safe='')}/{urllib.parse.quote(str(endpoint_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Extract embedded XML (if PDF/A-3) and parse CII/UBL into canonical zughook.invoice/v1 int64 JSON with optional webhook forwarding"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def get_v1_profiles(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List supported e-invoice profiles (EN16931, XRechnung 3.0.2, ZUGFeRD 2.5.2, Factur-X 1.09)"""
        return self.request("GET", f"/v1/profiles", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def post_v1_render(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Render ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML from a Stripe invoice payload"""
        return self.request("POST", f"/v1/render", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_datev(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0 in sandbox mode"""
        return self.request("POST", f"/v1/sandbox/datev", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_diff(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect tax-inclusive rounding and EN16931 field mapping in sandbox mode"""
        return self.request("POST", f"/v1/sandbox/diff", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_render(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Render a watermarked Sandbox ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML preview"""
        return self.request("POST", f"/v1/sandbox/render", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_validate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Validate ZUGFeRD PDF/A-3 or XRechnung/Factur-X XML in sandbox mode (max 4 MiB, rate-limited by IP)"""
        return self.request("POST", f"/v1/sandbox/validate", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List paid-tier push-only SFTP intake inboxes (sftp.zughook.dev)"""
        return self.request("GET", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a push-only SFTP intake inbox (zug_*)"""
        return self.request("POST", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a push-only SFTP intake inbox"""
        return self.request("GET", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update a push-only SFTP intake inbox"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a push-only SFTP intake inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_keys(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Add an SSH public key to a push-only SFTP inbox"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_inbox_id_keys_key_id(self, inbox_id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Remove an SSH public key from a push-only SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/keys/{urllib.parse.quote(str(key_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_inbox_id_rotate_password(self, inbox_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate the password credential for a push-only SFTP inbox"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(inbox_id), safe='')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List Managed SFTP Pull sources and active plan quotas (static egress 136.108.205.89)"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source and mint Cloud KMS/HSM client keypair"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe an external SFTP server for its SSH public host keys before creating a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a Managed SFTP Pull source"""
        return self.request("GET", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update or pause/resume a Managed SFTP Pull source"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_source_id(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a Managed SFTP Pull source and revoke its KMS/HSM key"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_pause(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause scheduled polling for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_poll_now(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger an immediate out-of-band poll run for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_promote_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote the pending rotated SSH key to active for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_source_id_rotate_key(self, source_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate a zero-downtime next SSH keypair for a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(source_id), safe='')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_push(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deliver an outbound e-invoice file via Managed SFTP Push (static egress IPv4 136.108.205.89)"""
        return self.request("POST", f"/v1/sftp/push", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_invoices(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List recent invoice and credit-note conversion records for the tenant"""
        return self.request("GET", f"/v1/tenant/invoices", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tenant_invoices_stripe_invoice_id_replay(self, stripe_invoice_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay a rejected or delivery-failed Stripe invoice or credit note"""
        return self.request("POST", f"/v1/tenant/invoices/{urllib.parse.quote(str(stripe_invoice_id), safe='')}/replay", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tenant_keys(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate a new tenant API key"""
        return self.request("POST", f"/v1/tenant/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_tenant_keys_key_hash(self, key_hash: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an API key by its SHA-256 key hash"""
        return self.request("DELETE", f"/v1/tenant/keys/{urllib.parse.quote(str(key_hash), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_me(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Fetch authenticated tenant profile, billing usage, API keys, and webhook endpoints"""
        return self.request("GET", f"/v1/tenant/me", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tenant_profile(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update seller profile, delivery configuration, default compliance profile, and Stripe key"""
        return self.request("POST", f"/v1/tenant/profile", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tenant_webhook_endpoints(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Register a Stripe webhook ingestion endpoint for the tenant"""
        return self.request("POST", f"/v1/tenant/webhook-endpoints", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_tenant_webhook_endpoints_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a registered Stripe webhook ingestion endpoint"""
        return self.request("DELETE", f"/v1/tenant/webhook-endpoints/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_validate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Validate inbound ZUGFeRD PDF/A-3 or XRechnung UBL/CII XML via KoSIT 1.6.3 and Mustang PDF/A-3"""
        return self.request("POST", f"/v1/validate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an EN16931 / XRechnung / Factur-X XML document"""
        return self.request("POST", f"/v1/verify", query=query, body=body, headers=headers, raw=raw)
