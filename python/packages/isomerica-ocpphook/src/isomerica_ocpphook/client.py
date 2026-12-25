"""Auto-generated zero-dependency Python client for ocpphook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.ocpphook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class OcppHookClient:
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
        """Liveness and service version health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def create_sandbox_key_auth_alias(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue free 2-charger sandbox API key"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def create_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create Stripe Checkout Session for starter, network, or scale"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def create_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create customer-scoped Stripe Billing Portal session"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def list_chargers(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List registered Charge Point IDs"""
        return self.request("GET", f"/v1/chargers", query=query, body=body, headers=headers, raw=raw)
    def create_charger(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision Charge Point ID and Basic Auth credentials"""
        return self.request("POST", f"/v1/chargers", query=query, body=body, headers=headers, raw=raw)
    def update_charger(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate charger Basic Auth password or metadata"""
        return self.request("PATCH", f"/v1/chargers/{urllib.parse.quote(str(cp_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_charger(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete registered Charge Point ID"""
        return self.request("DELETE", f"/v1/chargers/{urllib.parse.quote(str(cp_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def send_charger_call(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send serialized unified or raw downlink OCPP CALL"""
        return self.request("POST", f"/v1/chargers/{urllib.parse.quote(str(cp_id), safe='')}/call", query=query, body=body, headers=headers, raw=raw)
    def get_charger_status(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Live volatile-RAM charger WebSocket status"""
        return self.request("GET", f"/v1/chargers/{urllib.parse.quote(str(cp_id), safe='')}/status", query=query, body=body, headers=headers, raw=raw)
    def demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated virtual charger / RPC inspector endpoint"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def demo_verify_ocmf(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated Eichrecht OCMF signature & energy delta verifier (20 req/min)"""
        return self.request("POST", f"/v1/demo/ocmf", query=query, body=body, headers=headers, raw=raw)
    def demo_pricing(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Calculate monthly bill breakdown for a plan and charger count"""
        return self.request("GET", f"/v1/demo/pricing", query=query, body=body, headers=headers, raw=raw)
    def sync_idtags(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Sync up to 50,000 SHA-256(idTag) tokens for edge Authorize fallback"""
        return self.request("PUT", f"/v1/id-tags", query=query, body=body, headers=headers, raw=raw)
    def delete_idtag(self, sha256_hex: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete pre-hashed idTag token"""
        return self.request("DELETE", f"/v1/id-tags/{urllib.parse.quote(str(sha256_hex), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def list_load_groups(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List dynamic site load-balancing groups (Network / Scale)"""
        return self.request("GET", f"/v1/load-groups", query=query, body=body, headers=headers, raw=raw)
    def create_load_group(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a dynamic site load-balancing group (Network / Scale)"""
        return self.request("POST", f"/v1/load-groups", query=query, body=body, headers=headers, raw=raw)
    def get_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a load group"""
        return self.request("GET", f"/v1/load-groups/{urllib.parse.quote(str(group_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def update_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update a load group"""
        return self.request("PUT", f"/v1/load-groups/{urllib.parse.quote(str(group_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a load group"""
        return self.request("DELETE", f"/v1/load-groups/{urllib.parse.quote(str(group_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def rebalance_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Compute water-filling site power limits and dispatch OCPP SetChargingProfile"""
        return self.request("POST", f"/v1/load-groups/{urllib.parse.quote(str(group_id), safe='')}/rebalance", query=query, body=body, headers=headers, raw=raw)
    def normalize_frame(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless OCPP 1.6-J / 2.0.1 frame normalization and trace linting"""
        return self.request("POST", f"/v1/normalize", query=query, body=body, headers=headers, raw=raw)
    def verify_ocmf(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify German Eichrecht OCMF ECDSA signed metering frame (paid plans)"""
        return self.request("POST", f"/v1/ocmf/verify", query=query, body=body, headers=headers, raw=raw)
    def emit_ocpi(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Emit OCPI 2.2.1 Location, Session, or CDR object from exact integer EVSE units"""
        return self.request("POST", f"/v1/ocpi/emit", query=query, body=body, headers=headers, raw=raw)
    def list_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List webhook routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def create_route(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create HMAC-SHA256 webhook and Authorize callout route"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get route"""
        return self.request("GET", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def update_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update route"""
        return self.request("PATCH", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete route"""
        return self.request("DELETE", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def test_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send signed ocpphook.event/v1 test webhook"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}/test", query=query, body=body, headers=headers, raw=raw)
    def create_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue free 2-charger sandbox API key"""
        return self.request("POST", f"/v1/sandbox/key", query=query, body=body, headers=headers, raw=raw)
    def handle_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Process signed Stripe billing lifecycle webhook events"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Monthly active chargers and hard spend cap"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def update_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set hard monthly spend cap in USD cents"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
