"""Auto-generated zero-dependency Python client for as2hook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.as2hook.dev'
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


class AS2HookClient:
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
    def post_as2_station_id(self, station_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive RFC 4130 AS2 message and return synchronous/asynchronous signed MDN"""
        return self.request("POST", f"/as2/{_encode_path_segment(station_id, 'station_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_as2_station_id_mdn(self, station_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive asynchronous RFC 4130 MDN callback for an outbound AS2 transmission"""
        return self.request("POST", f"/as2/{_encode_path_segment(station_id, 'station_id')}/mdn", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("DELETE", f"/v1/loopback/shares/{_encode_path_segment(share_id, 'share_id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect ephemeral loopback session and diagnostic events"""
        return self.request("GET", f"/v1/loopback/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id_cert_pem(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download ephemeral loopback station X.509 certificate in PEM format"""
        return self.request("GET", f"/v1/loopback/{_encode_path_segment(id, 'id')}/cert.pem", query=query, body=body, headers=headers, raw=raw)
    def get_v1_loopback_id_events(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stream loopback diagnostic events over Server-Sent Events"""
        return self.request("GET", f"/v1/loopback/{_encode_path_segment(id, 'id')}/events", query=query, body=body, headers=headers, raw=raw)
    def post_v1_loopback_id_selftest(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger loopback preset self-test"""
        return self.request("POST", f"/v1/loopback/{_encode_path_segment(id, 'id')}/selftest", query=query, body=body, headers=headers, raw=raw)
    def get_v1_messages_dedup_id_bundle(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download .tar.zst WORM audit archive"""
        return self.request("GET", f"/v1/messages/{_encode_path_segment(dedup_id, 'dedup_id')}/bundle", query=query, body=body, headers=headers, raw=raw)
    def get_v1_messages_dedup_id_payload(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download raw decrypted payload for >512 KiB webhooks"""
        return self.request("GET", f"/v1/messages/{_encode_path_segment(dedup_id, 'dedup_id')}/payload", query=query, body=body, headers=headers, raw=raw)
    def post_v1_messages_dedup_id_replay(self, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay webhook from GCS audit bundle (Growth & Compliance plans)"""
        return self.request("POST", f"/v1/messages/{_encode_path_segment(dedup_id, 'dedup_id')}/replay", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_stations_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update station webhook or X12 settings"""
        return self.request("PATCH", f"/v1/stations/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an AS2 station"""
        return self.request("DELETE", f"/v1/stations/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_cert_exchange(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List partner self-serve certificate exchange invites for a station"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/cert-exchange", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_cert_exchange(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a time-limited partner self-serve certificate exchange invite link"""
        return self.request("POST", f"/v1/stations/{_encode_path_segment(id, 'id')}/cert-exchange", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_cert_exchange_invite_id(self, id: str, invite_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a partner self-serve certificate exchange invite immediately"""
        return self.request("DELETE", f"/v1/stations/{_encode_path_segment(id, 'id')}/cert-exchange/{_encode_path_segment(invite_id, 'invite_id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_cert_pem(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download station public X.509 certificate in PEM format"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/cert.pem", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_messages(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List recent inbound and outbound AS2 messages for a station"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/messages", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_partners(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List station partners"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/partners", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_partners(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Register trading partner (enforces 3 Starter / 10 Growth / 30 Compliance cap)"""
        return self.request("POST", f"/v1/stations/{_encode_path_segment(id, 'id')}/partners", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_stations_id_partners_partner_id(self, id: str, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update trading partner certificates, URLs, or AS2 crypto settings"""
        return self.request("PATCH", f"/v1/stations/{_encode_path_segment(id, 'id')}/partners/{_encode_path_segment(partner_id, 'partner_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_partners_partner_id(self, id: str, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a trading partner"""
        return self.request("DELETE", f"/v1/stations/{_encode_path_segment(id, 'id')}/partners/{_encode_path_segment(partner_id, 'partner_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_rotate_cert(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate station X.509 cert keeping previous key in secondary overlap slot"""
        return self.request("POST", f"/v1/stations/{_encode_path_segment(id, 'id')}/rotate-cert", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_secondary_cert(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Clear secondary certificate overlap slot on a station"""
        return self.request("DELETE", f"/v1/stations/{_encode_path_segment(id, 'id')}/secondary-cert", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_send(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send encrypted, signed, Zlib-compressed outbound AS2 message"""
        return self.request("POST", f"/v1/stations/{_encode_path_segment(id, 'id')}/send", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get AS2 <-> SFTP bridge configuration for a station (Growth / Compliance)"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def put_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create or update AS2 <-> SFTP bridge configuration (Growth / Compliance)"""
        return self.request("PUT", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_stations_id_sftp_bridge(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete station AS2 <-> SFTP bridge configuration"""
        return self.request("DELETE", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_manifest(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List inbound AS2 payloads ready for SFTP bridge delivery"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge/manifest", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_messages_dedup_id_bundle(self, id: str, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download .tar.zst non-repudiation audit bundle using station X-Bridge-Token or portal/API auth"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge/messages/{_encode_path_segment(dedup_id, 'dedup_id')}/bundle", query=query, body=body, headers=headers, raw=raw)
    def get_v1_stations_id_sftp_bridge_messages_dedup_id_payload(self, id: str, dedup_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Download decrypted inbound payload using station X-Bridge-Token or portal/API auth"""
        return self.request("GET", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge/messages/{_encode_path_segment(dedup_id, 'dedup_id')}/payload", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stations_id_sftp_bridge_outbound_enqueue(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Bridge an outbound SFTP file payload to an AS2 trading partner"""
        return self.request("POST", f"/v1/stations/{_encode_path_segment(id, 'id')}/sftp-bridge/outbound-enqueue", query=query, body=body, headers=headers, raw=raw)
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
        return self.request("DELETE", f"/v1/tenant/keys/{_encode_path_segment(key_hash, 'key_hash')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_tenant_me(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect tenant quotas, overage counters, and stations"""
        return self.request("GET", f"/v1/tenant/me", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect monthly AS2 usage, estimated overage, and hard spend cap"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set or clear monthly hard overage spend cap in USD cents (0 clears)"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
