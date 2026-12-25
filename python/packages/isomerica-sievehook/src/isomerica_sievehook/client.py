"""Auto-generated zero-dependency Python client for sievehook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.sievehook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class SieveHookClient:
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
        """Service liveness check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def get_v1_auth_presets(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List 1-click inbound provider webhook signature verification presets"""
        return self.request("GET", f"/v1/auth-presets", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout session for Pro or Scale plans"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session for the authenticated tenant"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly spend cap and alert webhook URL"""
        return self.request("POST", f"/v1/billing/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_billing_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly spend cap and alert webhook URL"""
        return self.request("PATCH", f"/v1/billing/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def post_v1_feedback(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Submit a product feature request or issue report"""
        return self.request("POST", f"/v1/feedback", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_route_id(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Ingest and filter a JSON webhook (up to 256 KiB)"""
        return self.request("POST", f"/v1/in/{urllib.parse.quote(str(route_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_playground_evaluate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Dry-run AST filter rules and dedupe key extraction statelessly"""
        return self.request("POST", f"/v1/playground/evaluate", query=query, body=body, headers=headers, raw=raw)
    def get_v1_recipes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List curated filter AST and Contract-Guard webhook recipes"""
        return self.request("GET", f"/v1/recipes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_recipes_recipe_id(self, recipe_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a curated filter & contract-guard recipe by ID"""
        return self.request("GET", f"/v1/recipes/{urllib.parse.quote(str(recipe_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List configured filter routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a filter & deduplication route"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_route_id(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get route configuration and live statistics"""
        return self.request("GET", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_routes_route_id(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update a filter & deduplication route"""
        return self.request("PATCH", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_route_id(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a route"""
        return self.request("DELETE", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_route_id_dedupe(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Reset active dedupe hashes for a route"""
        return self.request("DELETE", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}/dedupe", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_route_id_gcs_verify(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify GCS bucket access marker for SA impersonation object dedupe"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}/gcs/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_route_id_stats(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect egress bytes saved and per-rule drop counts"""
        return self.request("GET", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}/stats", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_route_id_test(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Dry-run stored route rules against sample JSON"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(route_id), safe='')}/test", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision a free Sandbox tenant and API key"""
        return self.request("POST", f"/v1/signup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup_declined(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Record signup-closed CTA click analytics"""
        return self.request("POST", f"/v1/signup/declined", query=query, body=body, headers=headers, raw=raw)
    def get_v1_signup_gate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Check current signup gate availability"""
        return self.request("GET", f"/v1/signup/gate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup_waitlist(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Join the signup waitlist when signups are closed"""
        return self.request("POST", f"/v1/signup/waitlist", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Handle signed Stripe subscription and checkout lifecycle webhooks"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
