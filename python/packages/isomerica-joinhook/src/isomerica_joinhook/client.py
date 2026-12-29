"""Auto-generated zero-dependency Python client for joinhook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.joinhook.dev'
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


class JoinHookClient:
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
        """Published Ed25519 verification keys for JoinHook proof-of-receipt certificates"""
        return self.request("GET", f"/.well-known/receipt-keys.json", query=query, body=body, headers=headers, raw=raw)
    def get_healthz(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Liveness probe"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Configure monthly spend cap cents and threshold alert webhook"""
        return self.request("POST", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Configure monthly spend cap cents and threshold alert webhook"""
        return self.request("PATCH", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List correlation barriers"""
        return self.request("GET", f"/v1/barriers", query=query, body=body, headers=headers, raw=raw)
    def post_v1_barriers(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a correlation barrier"""
        return self.request("POST", f"/v1/barriers", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get barrier config & stats"""
        return self.request("GET", f"/v1/barriers/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_barriers_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update barrier config"""
        return self.request("PATCH", f"/v1/barriers/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_barriers_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete barrier"""
        return self.request("DELETE", f"/v1/barriers/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers_id_dlq(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List failed outbox deliveries"""
        return self.request("GET", f"/v1/barriers/{_encode_path_segment(id, 'id')}/dlq", query=query, body=body, headers=headers, raw=raw)
    def post_v1_barriers_id_dlq_replay(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay failed outbox deliveries"""
        return self.request("POST", f"/v1/barriers/{_encode_path_segment(id, 'id')}/dlq/replay", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers_id_exceptions(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List pending and resolved exception correlations"""
        return self.request("GET", f"/v1/barriers/{_encode_path_segment(id, 'id')}/exceptions", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_barriers_id_exceptions_review_links_review_id(self, id: str, review_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke an exception review link"""
        return self.request("DELETE", f"/v1/barriers/{_encode_path_segment(id, 'id')}/exceptions/review-links/{_encode_path_segment(review_id, 'review_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_barriers_id_exceptions_key_hash_resolve(self, id: str, key_hash: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Resolve a held discrepancy exception with a signed audit receipt"""
        return self.request("POST", f"/v1/barriers/{_encode_path_segment(id, 'id')}/exceptions/{_encode_path_segment(key_hash, 'key_hash')}/resolve", query=query, body=body, headers=headers, raw=raw)
    def post_v1_barriers_id_exceptions_key_hash_review_link(self, id: str, key_hash: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Mint a time-limited, action-scoped exception review link (/s/rev_<token>)"""
        return self.request("POST", f"/v1/barriers/{_encode_path_segment(id, 'id')}/exceptions/{_encode_path_segment(key_hash, 'key_hash')}/review-link", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers_id_stats(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Barrier open/matched/discrepancy/timeout counters"""
        return self.request("GET", f"/v1/barriers/{_encode_path_segment(id, 'id')}/stats", query=query, body=body, headers=headers, raw=raw)
    def get_v1_barriers_id_status(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Metadata-only correlation status by raw key (HMAC lookup, zero payload cleartext)"""
        return self.request("GET", f"/v1/barriers/{_encode_path_segment(id, 'id')}/status", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout Session for Pro, Scale, or the 4-service Webhook Pipeline Bundle"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Customer Portal Session"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def post_v1_eval(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless virtual-clock timeline simulator"""
        return self.request("POST", f"/v1/eval", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_barrier_id(self, barrier_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Multiplexed slot ingest via X-Hook-Slot or match predicates"""
        return self.request("POST", f"/v1/in/{_encode_path_segment(barrier_id, 'barrier_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_barrier_id_slot(self, barrier_id: str, slot: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Direct zero-glue per-slot ingest"""
        return self.request("POST", f"/v1/in/{_encode_path_segment(barrier_id, 'barrier_id')}/{_encode_path_segment(slot, 'slot')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_playground_evaluate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless virtual-clock timeline simulator"""
        return self.request("POST", f"/v1/playground/evaluate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_issue(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue a signed Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an Ed25519 proof-of-receipt certificate and optional SHA-256 digest"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def get_v1_shares(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List read-only share links"""
        return self.request("GET", f"/v1/shares", query=query, body=body, headers=headers, raw=raw)
    def post_v1_shares(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a time-limited read-only share link"""
        return self.request("POST", f"/v1/shares", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_shares_id(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Revoke a read-only share link"""
        return self.request("DELETE", f"/v1/shares/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision a Sandbox API key"""
        return self.request("POST", f"/v1/signup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive signed Stripe billing webhooks"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_suite_status(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect authenticated tenant and unified iso_suite_* bundle status"""
        return self.request("GET", f"/v1/suite/status", query=query, body=body, headers=headers, raw=raw)
    def post_v1_tolerance_evaluate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless exact *big.Rat tolerance-band dry-run evaluator"""
        return self.request("POST", f"/v1/tolerance/evaluate", query=query, body=body, headers=headers, raw=raw)
