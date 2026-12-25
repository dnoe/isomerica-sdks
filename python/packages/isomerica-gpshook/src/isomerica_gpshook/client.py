"""Auto-generated zero-dependency Python client for gpshook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.gpshook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class GpsHookClient:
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
        """Service health probe"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request 5-device sandbox API key"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create Stripe Checkout Session for starter, fleet, or scale"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to customer-scoped Stripe Billing Portal session"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create customer-scoped Stripe Billing Portal session"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_decode(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless hex/binary/ASCII decode to gpshook.telemetry/v1 or GeoJSON"""
        return self.request("POST", f"/v1/decode", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public hex/ASCII packet dissector for the web workbench"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def get_v1_demo_pricing(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Calculate exact monthly bill breakdown for a plan and device count"""
        return self.request("GET", f"/v1/demo/pricing", query=query, body=body, headers=headers, raw=raw)
    def get_v1_devices(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List registered masked devices"""
        return self.request("GET", f"/v1/devices", query=query, body=body, headers=headers, raw=raw)
    def post_v1_devices(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Register tracker IMEI (SHA-256 allowlist)"""
        return self.request("POST", f"/v1/devices", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_devices_imei(self, imei: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deregister device IMEI and close active socket"""
        return self.request("DELETE", f"/v1/devices/{urllib.parse.quote(str(imei), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_devices_imei_command(self, imei: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send downlink Codec 12 or Queclink AT+GT command"""
        return self.request("POST", f"/v1/devices/{urllib.parse.quote(str(imei), safe='')}/command", query=query, body=body, headers=headers, raw=raw)
    def get_v1_devices_imei_status(self, imei: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Live volatile-RAM socket health"""
        return self.request("GET", f"/v1/devices/{urllib.parse.quote(str(imei), safe='')}/status", query=query, body=body, headers=headers, raw=raw)
    def get_v1_geofences(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List circle and polygon geofences (Fleet / Scale)"""
        return self.request("GET", f"/v1/geofences", query=query, body=body, headers=headers, raw=raw)
    def post_v1_geofences(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a circle or polygon geofence using integer 1e-7 degree coordinates (Fleet / Scale)"""
        return self.request("POST", f"/v1/geofences", query=query, body=body, headers=headers, raw=raw)
    def post_v1_geofences_evaluate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Evaluate geofence enter/exit transitions and ignition-to-ignition trip rollups on a batch of telemetry events"""
        return self.request("POST", f"/v1/geofences/evaluate", query=query, body=body, headers=headers, raw=raw)
    def get_v1_geofences_geofence_id(self, geofence_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a geofence"""
        return self.request("GET", f"/v1/geofences/{urllib.parse.quote(str(geofence_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def put_v1_geofences_geofence_id(self, geofence_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update a geofence"""
        return self.request("PUT", f"/v1/geofences/{urllib.parse.quote(str(geofence_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_geofences_geofence_id(self, geofence_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a geofence"""
        return self.request("DELETE", f"/v1/geofences/{urllib.parse.quote(str(geofence_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_keys(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List API keys for the authenticated tenant"""
        return self.request("GET", f"/v1/keys", query=query, body=body, headers=headers, raw=raw)
    def post_v1_keys_rotate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Mint a new API key with optional revocation of the caller key"""
        return self.request("POST", f"/v1/keys/rotate", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_keys_prefix(self, prefix: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an API key by prefix (cannot revoke the last active key)"""
        return self.request("DELETE", f"/v1/keys/{urllib.parse.quote(str(prefix), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List webhook routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create HMAC-SHA256 webhook destination"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get webhook route metadata (secret omitted)"""
        return self.request("GET", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update webhook route settings"""
        return self.request("PATCH", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete webhook route"""
        return self.request("DELETE", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_id_rotate_secret(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate HMAC-SHA256 webhook signing secret"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}/rotate-secret", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_id_test(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send a synthetic signed test telemetry event without enqueueing retries"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}/test", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request 5-device sandbox API key (alias of /v1/auth/sandbox-key)"""
        return self.request("POST", f"/v1/sandbox/key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stripe billing webhook receiver"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Monthly active devices, packet count, and hard spend cap"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set hard monthly spend cap in USD cents"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
