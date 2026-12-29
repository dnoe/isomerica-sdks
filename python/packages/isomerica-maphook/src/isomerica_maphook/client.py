"""Auto-generated zero-dependency Python client for maphook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.maphook.dev'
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


class MapHookClient:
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

    def get_healthz(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Service health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly overage spend cap and threshold alert webhook"""
        return self.request("POST", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly overage spend cap and threshold alert webhook"""
        return self.request("PATCH", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout session for Pro or Scale plans"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session for the authenticated tenant"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_infer(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deterministically infer a zero-float MapSpec JSON program from sample input and desired output JSON"""
        return self.request("POST", f"/v1/demo/infer", query=query, body=body, headers=headers, raw=raw)
    def get_v1_dictionaries(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List Tier 2 shared crosswalk dictionaries and plan quota usage"""
        return self.request("GET", f"/v1/dictionaries", query=query, body=body, headers=headers, raw=raw)
    def get_v1_dictionaries_name(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Retrieve decrypted Tier 2 shared crosswalk dictionary (Pro/Scale)"""
        return self.request("GET", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}", query=query, body=body, headers=headers, raw=raw)
    def put_v1_dictionaries_name(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create or replace an AES-256-GCM encrypted Tier 2 shared crosswalk dictionary (Pro/Scale)"""
        return self.request("PUT", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_dictionaries_name(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a Tier 2 shared crosswalk dictionary (Pro/Scale)"""
        return self.request("DELETE", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_dictionaries_name_csv(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Export Tier 2 crosswalk dictionary as RFC 4180 CSV (Pro/Scale)"""
        return self.request("GET", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/csv", query=query, body=body, headers=headers, raw=raw)
    def post_v1_dictionaries_name_csv(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Bulk import/sync Tier 2 crosswalk dictionary from CSV (replace or merge mode, Pro/Scale)"""
        return self.request("POST", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/csv", query=query, body=body, headers=headers, raw=raw)
    def get_v1_dictionaries_name_lookup(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Perform single forward or reverse crosswalk dictionary lookup (Pro/Scale)"""
        return self.request("GET", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/lookup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_dictionaries_name_lookup(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Perform batch (1..250 keys) forward or reverse crosswalk lookup (Pro/Scale)"""
        return self.request("POST", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/lookup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_dictionaries_name_rollback(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Restore a prior immutable dictionary snapshot as a new monotonic version (Pro/Scale)"""
        return self.request("POST", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/rollback", query=query, body=body, headers=headers, raw=raw)
    def get_v1_dictionaries_name_versions(self, name: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List immutable version snapshots for a Tier 2 crosswalk dictionary (Pro/Scale)"""
        return self.request("GET", f"/v1/dictionaries/{_encode_path_segment(name, 'name')}/versions", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_route_id(self, route_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Zero-retention webhook ingest, split, transform, and primary/tee dispatch"""
        return self.request("POST", f"/v1/in/{_encode_path_segment(route_id, 'route_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_playground_evaluate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Evaluate an output-shaped mapping program against sample JSON"""
        return self.request("POST", f"/v1/playground/evaluate", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List mapping routes and delivery telemetry"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create an output-shaped mapping, splitting, and routing endpoint"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect route configuration and decrypted program"""
        return self.request("GET", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Atomically update route program, policies, or secrets"""
        return self.request("PATCH", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete route"""
        return self.request("DELETE", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_id_test(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Dry-run a route against a sample payload and live Tier 2 shared dictionaries"""
        return self.request("POST", f"/v1/routes/{_encode_path_segment(id, 'id')}/test", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List push-only map_ SFTP inboxes for tenant (Pro/Scale)"""
        return self.request("GET", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create push-only map_ SFTP inbox and trigger on-demand SFTP ingress (Pro/Scale)"""
        return self.request("POST", f"/v1/sftp/inboxes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect an SFTP inbox configuration"""
        return self.request("GET", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update SFTP inbox default route, CIDRs, error webhook, or flags"""
        return self.request("PATCH", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_keys(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Attach an SSH public key to an SFTP inbox"""
        return self.request("POST", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}/keys", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_inboxes_id_keys_key_id(self, id: str, key_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an SSH public key from an SFTP inbox"""
        return self.request("DELETE", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}/keys/{_encode_path_segment(key_id, 'key_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_inboxes_id_rotate_password(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate or disable the fallback SFTP password token"""
        return self.request("POST", f"/v1/sftp/inboxes/{_encode_path_segment(id, 'id')}/rotate-password", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List tenant Managed SFTP Pull sources and plan quotas"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source bound to an inbox with default_route_id"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe and fetch SSH host-key fingerprints for Managed SFTP Pull pinning"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect a Managed SFTP Pull source"""
        return self.request("GET", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update mutable Managed SFTP Pull source settings"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a Managed SFTP Pull source"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_pause(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_poll_now(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger immediate poll on Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_promote_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote pending SSH key to active"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_rotate_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate pending SSH key version for zero-downtime rotation"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_push(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89)"""
        return self.request("POST", f"/v1/sftp/push", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision a free Sandbox API key"""
        return self.request("POST", f"/v1/signup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive and verify signed Stripe subscription and checkout webhook events"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_suite_status(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect authenticated tenant and unified iso_suite_* bundle status"""
        return self.request("GET", f"/v1/suite/status", query=query, body=body, headers=headers, raw=raw)
    def get_v1_templates(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List curated ERP output mapping templates with optional erp/q filters"""
        return self.request("GET", f"/v1/templates", query=query, body=body, headers=headers, raw=raw)
    def get_v1_templates_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Retrieve a single curated ERP output mapping template"""
        return self.request("GET", f"/v1/templates/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_transform(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Transform JSON synchronously using an inline MapSpec program or a saved route_id (bills 1 metered unit)"""
        return self.request("POST", f"/v1/transform", query=query, body=body, headers=headers, raw=raw)
