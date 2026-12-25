"""Auto-generated zero-dependency Python client for as2hook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.as2hook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class AS2HookClient:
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
    def post_v1_auth_magic_link(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request email magic-link login for tenant portal"""
        return self.request("POST", f"/v1/auth/magic-link", query=query, body=body, headers=headers, raw=raw)
    def get_v1_auth_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Render magic-link confirmation form without consuming token"""
        return self.request("GET", f"/v1/auth/verify", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Consume magic-link token and establish portal session cookie"""
        return self.request("POST", f"/v1/auth/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to Stripe Checkout session for the selected plan"""
        return self.request("GET", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create Stripe Checkout redirect from JSON or query parameters"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect authenticated tenant to Stripe Billing Portal"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Process signed Stripe webhook events"""
        return self.request("POST", f"/v1/billing/stripe-webhook", query=query, body=body, headers=headers, raw=raw)
    def post_v1_loopback_sessions(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Allocate ephemeral 2-hour LOOP-* diagnostic station (CLI / v1 format)"""
        return self.request("POST", f"/v1/loopback/sessions", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_shares(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List read-only AS2 loopback conformance share links"""
        return self.request("GET", f"/v1/loopback/shares", query=query, body=body, headers=headers, raw=raw)
    def post_v1_loopback_shares(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a time-limited, revocable read-only AS2 loopback conformance report"""
        return self.request("POST", f"/v1/loopback/shares", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_loopback_shares_share_id(self, share_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a read-only loopback conformance share link"""
        return self.request("DELETE", f"/v1/loopback/shares/{urllib.parse.quote(str(share_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect ephemeral loopback session and diagnostic events"""
        return self.request("GET", f"/v1/loopback/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id_cert_pem(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download ephemeral loopback station X.509 certificate in PEM format"""
        return self.request("GET", f"/v1/loopback/{urllib.parse.quote(str(id), safe='')}/cert.pem", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id_events(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stream loopback diagnostic events over Server-Sent Events"""
        return self.request("GET", f"/v1/loopback/{urllib.parse.quote(str(id), safe='')}/events", query=query, body=body, headers=headers, raw=raw)
    def post_v1_loopback_id_selftest(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger loopback preset self-test"""
        return self.request("POST", f"/v1/loopback/{urllib.parse.quote(str(id), safe='')}/selftest", query=query, body=body, headers=headers, raw=raw)
    def get_v1_messages_dedup_id_bundle(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download .tar.zst WORM audit archive"""
        return self.request("GET", f"/v1/messages/{urllib.parse.quote(str(dedup_id), safe='')}/bundle", query=query, body=body, headers=headers, raw=raw)
    def get_v1_messages_dedup_id_payload(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download raw decrypted payload for >512 KiB webhooks"""
        return self.request("GET", f"/v1/messages/{urllib.parse.quote(str(dedup_id), safe='')}/payload", query=query, body=body, headers=headers, raw=raw)
    def post_v1_messages_dedup_id_replay(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay webhook from GCS audit bundle (Growth & Compliance plans)"""
        return self.request("POST", f"/v1/messages/{urllib.parse.quote(str(dedup_id), safe='')}/replay", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List stations"""
        return self.request("GET", f"/v1/stations", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create AS2 station with KMS-wrapped RSA-2048 key"""
        return self.request("POST", f"/v1/stations", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get station details and inbound AS2 URL"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_stations_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update station webhook or X12 settings"""
        return self.request("PATCH", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an AS2 station"""
        return self.request("DELETE", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_cert_exchange(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List partner self-serve certificate exchange invites for a station"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/cert-exchange", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_cert_exchange(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a time-limited partner self-serve certificate exchange invite link"""
        return self.request("POST", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/cert-exchange", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_cert_exchange_invite_id(self, id: str, invite_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a partner self-serve certificate exchange invite immediately"""
        return self.request("DELETE", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/cert-exchange/{urllib.parse.quote(str(invite_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_cert_pem(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download station public X.509 certificate in PEM format"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/cert.pem", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_messages(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List recent inbound and outbound AS2 messages for a station"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/messages", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_partners(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List station partners"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/partners", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_partners(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Register trading partner (enforces 3 Starter / 10 Growth / 30 Compliance cap)"""
        return self.request("POST", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/partners", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_stations_id_partners_partner_id(self, id: str, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update trading partner certificates, URLs, or AS2 crypto settings"""
        return self.request("PATCH", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/partners/{urllib.parse.quote(str(partner_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_partners_partner_id(self, id: str, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a trading partner"""
        return self.request("DELETE", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/partners/{urllib.parse.quote(str(partner_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_rotate_cert(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate station X.509 cert keeping previous key in secondary overlap slot"""
        return self.request("POST", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/rotate-cert", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_secondary_cert(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Clear secondary certificate overlap slot on a station"""
        return self.request("DELETE", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/secondary-cert", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_send(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send encrypted, signed, Zlib-compressed outbound AS2 message"""
        return self.request("POST", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/send", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get AS2 <-> SFTP bridge configuration for a station (Growth / Compliance)"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def put_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create or update AS2 <-> SFTP bridge configuration (Growth / Compliance)"""
        return self.request("PUT", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete station AS2 <-> SFTP bridge configuration"""
        return self.request("DELETE", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_manifest(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List inbound AS2 payloads ready for SFTP bridge delivery"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge/manifest", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_messages_dedup_id_bundle(self, id: str, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download .tar.zst non-repudiation audit bundle using station X-Bridge-Token or portal/API auth"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge/messages/{urllib.parse.quote(str(dedup_id), safe='')}/bundle", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_messages_dedup_id_payload(self, id: str, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download decrypted inbound payload using station X-Bridge-Token or portal/API auth"""
        return self.request("GET", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge/messages/{urllib.parse.quote(str(dedup_id), safe='')}/payload", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_sftp_bridge_outbound_enqueue(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Bridge an outbound SFTP file payload to an AS2 trading partner"""
        return self.request("POST", f"/v1/stations/{urllib.parse.quote(str(id), safe='')}/sftp-bridge/outbound-enqueue", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_cert_alerts(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List station and partner certificate expiry alerts"""
        return self.request("GET", f"/v1/tenant/cert-alerts", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_cert_rollover(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Evaluate dual-certificate zero-downtime rollover readiness across stations and partners"""
        return self.request("GET", f"/v1/tenant/cert-rollover", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tenant_keys(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create tenant Bearer API key"""
        return self.request("POST", f"/v1/tenant/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_tenant_keys_key_hash(self, key_hash: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a tenant Bearer API key"""
        return self.request("DELETE", f"/v1/tenant/keys/{urllib.parse.quote(str(key_hash), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_me(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect tenant quotas, overage counters, and stations"""
        return self.request("GET", f"/v1/tenant/me", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect monthly AS2 usage, estimated overage, and hard spend cap"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set or clear monthly hard overage spend cap in USD cents (0 clears)"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
