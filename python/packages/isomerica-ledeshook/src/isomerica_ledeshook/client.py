"""Auto-generated zero-dependency Python client for ledeshook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.ledeshook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class LedesHookClient:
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
    def post_v1_auth_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue free lds_test_ sandbox key (50 units/mo)"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe checkout session for Metered Pro or Platform / OEM"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def get_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to the Stripe customer billing portal"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe customer billing portal session URL"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_convert(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Lossless cross-dialect LEDES conversion (with optional JSON currency/tax overlay)"""
        return self.request("POST", f"/v1/convert", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated 48 KiB demo pre-flight inspector (0 billed units)"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def post_v1_generate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Serialize ledeshook.invoice/v1 JSON into deterministic 1998B, 98BI V2, or XML 2.1"""
        return self.request("POST", f"/v1/generate", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ocg_rulesets(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List custom Outside Counsel Guidelines (OCG) rulesets for tenant (paid plans)"""
        return self.request("GET", f"/v1/ocg/rulesets", query=query, body=body, headers=headers, raw=raw)
    def post_v1_ocg_rulesets(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a custom Outside Counsel Guidelines (OCG) ruleset (paid plans)"""
        return self.request("POST", f"/v1/ocg/rulesets", query=query, body=body, headers=headers, raw=raw)
    def get_v1_ocg_rulesets_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a custom OCG ruleset"""
        return self.request("GET", f"/v1/ocg/rulesets/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def put_v1_ocg_rulesets_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replace/update a custom OCG ruleset"""
        return self.request("PUT", f"/v1/ocg/rulesets/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_ocg_rulesets_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a custom OCG ruleset"""
        return self.request("DELETE", f"/v1/ocg/rulesets/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Parse LEDES 1998B / 98BI V2 / XML 2.0/2.1 into ledeshook.invoice/v1 JSON + portal diagnostics"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List @in.ledeshook.dev SMTP-to-webhook routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create @in.ledeshook.dev SMTP-to-webhook route"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get an SMTP-to-webhook route"""
        return self.request("GET", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update an SMTP-to-webhook route"""
        return self.request("PATCH", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SMTP-to-webhook route"""
        return self.request("DELETE", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_id_test(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send a synthetic test webhook delivery for a route"""
        return self.request("POST", f"/v1/routes/{urllib.parse.quote(str(id), safe='')}/test", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List zero-disk sftp.ledeshook.dev push-only SFTP inboxes"""
        return self.request("GET", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create sftp.ledeshook.dev push-only SFTP inbox (lds_<slug>)"""
        return self.request("POST", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get an SFTP inbox"""
        return self.request("GET", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update an SFTP inbox"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_keys(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Add an SSH public key to an SFTP inbox"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id_keys_key_id(self, id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Remove an SSH public key from an SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/keys/{urllib.parse.quote(str(key_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_rotate_password(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate or re-enable SFTP inbox password"""
        return self.request("POST", f"/v1/sftp/inboxes/{urllib.parse.quote(str(id), safe='')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List Managed SFTP Pull sources and quotas"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source backed by Cloud KMS SSH keys"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe SSH host-key fingerprints for Managed SFTP Pull pinning"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect Managed SFTP Pull source"""
        return self.request("GET", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update Managed SFTP Pull source"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete Managed SFTP Pull source"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_pause(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_poll_now(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger immediate poll"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_promote_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote pending SSH key to active"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_rotate_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate pending SSH key for rotation"""
        return self.request("POST", f"/v1/sftp/pull-sources/{urllib.parse.quote(str(id), safe='')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive signed Stripe billing webhook events"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get live monthly unit usage and hard spend cap"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update hard monthly spend cap in cents"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
    def post_v1_validate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Run portal pre-flight conformance and math checks without echoing narratives"""
        return self.request("POST", f"/v1/validate", query=query, body=body, headers=headers, raw=raw)
