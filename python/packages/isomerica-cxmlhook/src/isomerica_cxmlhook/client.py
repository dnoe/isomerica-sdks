"""Auto-generated zero-dependency Python client for cxmlhook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.cxmlhook.dev'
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


class CxmlHookClient:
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
    def get_healthz(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Service health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_rotate_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Mint a new API key and revoke prior keys for the authenticated tenant"""
        return self.request("POST", f"/v1/auth/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_auth_sandbox_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision a free Sandbox API key by email (gated by lab.isomerica.net)"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout session for Metered Pro or Platform / OEM"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Customer Portal session for the authenticated tenant"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_connectors_shopify_cart_return(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Convert Shopify /cart.js JSON + punchout_token into a PunchOut return payload (1 unit)"""
        return self.request("POST", f"/v1/connectors/shopify/cart-return", query=query, body=body, headers=headers, raw=raw)
    def post_v1_connectors_shopify_draft_order(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Convert cXML OrderRequest or canonical JSON into Shopify Admin Draft Order JSON (1 unit)"""
        return self.request("POST", f"/v1/connectors/shopify/draft-order", query=query, body=body, headers=headers, raw=raw)
    def post_v1_connectors_woocommerce_cart_return(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Convert WooCommerce Store API cart JSON + punchout_token into a PunchOut return payload (1 unit)"""
        return self.request("POST", f"/v1/connectors/woocommerce/cart-return", query=query, body=body, headers=headers, raw=raw)
    def post_v1_connectors_woocommerce_order(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Convert cXML OrderRequest or canonical JSON into WooCommerce REST v3 Order JSON (1 unit)"""
        return self.request("POST", f"/v1/connectors/woocommerce/order", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_buyer_harness_roundtrip(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Virtual Buyer Harness — simulate cart return, OrderRequest, InvoiceDetailRequest + 3-way match, or custom XML audit"""
        return self.request("POST", f"/v1/demo/buyer-harness/roundtrip", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_buyer_harness_setup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Virtual Ariba/Coupa/OCI Buyer Harness — generate PunchOutSetupRequest and sealed demo token"""
        return self.request("POST", f"/v1/demo/buyer-harness/setup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_connectors_translate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public demo translator for Shopify and WooCommerce PunchOut carts and cXML OrderRequests"""
        return self.request("POST", f"/v1/demo/connectors/translate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public unauthenticated pre-flight workbench for cXML 1.2 and SAP OCI payloads (48 KiB max)"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_punchout_sim_deliver(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """PunchOut Simulator — deliver cart payload to built-in loopback receiver or SSRF-checked HTTPS webhook"""
        return self.request("POST", f"/v1/demo/punchout-sim/deliver", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_punchout_sim_return(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """PunchOut Simulator — build PunchOutOrderMessage XML or SAP OCI NEW_ITEM HTML auto-post form from mock cart"""
        return self.request("POST", f"/v1/demo/punchout-sim/return", query=query, body=body, headers=headers, raw=raw)
    def post_v1_demo_punchout_sim_setup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """PunchOut Simulator — generate simulated PunchOutSetupRequest or SAP OCI launch params and sealed token"""
        return self.request("POST", f"/v1/demo/punchout-sim/setup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_generate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate reconciled cXML 1.2 from cxmlhook.document/v1 JSON"""
        return self.request("POST", f"/v1/generate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_inbound_tenant_id_cxml(self, tenant_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inbound Ariba/Coupa/Jaggaer cXML 1.2 webhook endpoint"""
        return self.request("POST", f"/v1/inbound/{_encode_path_segment(tenant_id, 'tenant_id')}/cxml", query=query, body=body, headers=headers, raw=raw)
    def post_v1_inbound_tenant_id_oci(self, tenant_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inbound SAP OCI 4.0/5.0 PunchOut form POST redirect endpoint"""
        return self.request("POST", f"/v1/inbound/{_encode_path_segment(tenant_id, 'tenant_id')}/oci", query=query, body=body, headers=headers, raw=raw)
    def post_v1_inbound_tenant_id_stripe(self, tenant_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inbound Stripe webhook signed with Stripe-Signature for PO-matched cXML invoice translation"""
        return self.request("POST", f"/v1/inbound/{_encode_path_segment(tenant_id, 'tenant_id')}/stripe", query=query, body=body, headers=headers, raw=raw)
    def post_v1_parse(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Parse cXML or multipart/related into cxmlhook.document/v1"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def get_v1_partners(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List buyer partners"""
        return self.request("GET", f"/v1/partners", query=query, body=body, headers=headers, raw=raw)
    def post_v1_partners(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create buyer partner"""
        return self.request("POST", f"/v1/partners", query=query, body=body, headers=headers, raw=raw)
    def get_v1_partners_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get buyer partner by ID"""
        return self.request("GET", f"/v1/partners/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_partners_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update buyer partner by ID"""
        return self.request("PATCH", f"/v1/partners/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_partners_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete buyer partner by ID"""
        return self.request("DELETE", f"/v1/partners/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_punchout_return(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Exchange sealed ptok_v1_... token + cart JSON for cXML or SAP OCI auto-post HTML"""
        return self.request("POST", f"/v1/punchout/return", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List @in.cxmlhook.dev SMTP routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create SMTP route"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get SMTP route by ID"""
        return self.request("GET", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update SMTP route by ID"""
        return self.request("PATCH", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_routes_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete SMTP route by ID"""
        return self.request("DELETE", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_routes_id_test(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send a signed test webhook event to an SMTP route's webhook URL"""
        return self.request("POST", f"/v1/routes/{_encode_path_segment(id, 'id')}/test", query=query, body=body, headers=headers, raw=raw)
    def post_v1_send(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Dispatch validated cXML to partner endpoint and parse synchronous Response"""
        return self.request("POST", f"/v1/send", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List Managed SFTP Pull sources and quotas"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source delivering parsed cXML webhooks"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_probe_hostkey(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe SSH host-key fingerprints for Managed SFTP Pull pinning"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect Managed SFTP Pull source"""
        return self.request("GET", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update Managed SFTP Pull source"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_sftp_pull_sources_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete Managed SFTP Pull source"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_pause(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/pause", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_poll_now(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger immediate poll"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_promote_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote pending SSH key to active"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_sftp_pull_sources_id_rotate_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate pending SSH key for rotation"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_bridge(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Translate Stripe invoice.finalized webhook to Coupa/Ariba InvoiceDetailRequest"""
        return self.request("POST", f"/v1/stripe-bridge", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stripe billing lifecycle webhook receiver"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Current period usage and spend breakdown"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def put_v1_usage_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set hard USD spend cap, alert webhook URL, and Stripe Bridge webhook secret"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
    def post_v1_validate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Run buyer-network pre-flight checks (Ariba, Coupa, Jaggaer, Oracle)"""
        return self.request("POST", f"/v1/validate", query=query, body=body, headers=headers, raw=raw)
