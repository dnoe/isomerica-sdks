"""Auto-generated zero-dependency Python client for spoolhook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.spoolhook.dev'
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


class SpoolHookClient:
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
        """Liveness health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def post_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly spend cap and alert webhook URL"""
        return self.request("POST", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_account_spend_controls(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update monthly spend cap and alert webhook URL"""
        return self.request("PATCH", f"/v1/account/spend-controls", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_checkout(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Checkout session for Pro or Scale plans"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def post_v1_billing_portal(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Stripe Billing Portal session"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def get_v1_events_event_id(self, event_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect delivery status & sanitized attempt history"""
        return self.request("GET", f"/v1/events/{_encode_path_segment(event_id, 'event_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_feedback(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Submit public feature request or bug report"""
        return self.request("POST", f"/v1/feedback", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Ingest a JSON webhook (up to 256 KiB)"""
        return self.request("POST", f"/v1/in/{_encode_path_segment(queue_id, 'queue_id')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List configured push/pull queues"""
        return self.request("GET", f"/v1/queues", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a push or behind-NAT pull queue"""
        return self.request("POST", f"/v1/queues", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get queue configuration and circuit status"""
        return self.request("GET", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update queue shaping, target URL, or paused_until maintenance hold"""
        return self.request("PATCH", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a queue and its pending deliveries"""
        return self.request("DELETE", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_ack(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Acknowledge a pull lease and immediately crypto-shred payload"""
        return self.request("POST", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/ack", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id_dlq(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List dead-lettered events"""
        return self.request("GET", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/dlq", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_dlq_replay(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay dead-lettered events back into active delivery"""
        return self.request("POST", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/dlq/replay", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id_dlq_stats(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Aggregate dead-lettered event counts by status, error class, and age"""
        return self.request("GET", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/dlq/stats", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_queues_queue_id_dlq_event_id(self, queue_id: str, event_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a dead-lettered event and clear its dedupe key"""
        return self.request("DELETE", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/dlq/{_encode_path_segment(event_id, 'event_id')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_nack(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Negative-acknowledge a pull lease with backoff or dead-letter"""
        return self.request("POST", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/nack", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_pull(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Long-poll a batch of encrypted webhooks from behind NAT"""
        return self.request("POST", f"/v1/queues/{_encode_path_segment(queue_id, 'queue_id')}/pull", query=query, body=body, headers=headers, raw=raw)
    def post_v1_receipts_verify(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify an isomerica.receipt/v1 Ed25519 proof-of-receipt certificate"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Provision a free Sandbox tenant and API key"""
        return self.request("POST", f"/v1/signup", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup_declined(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Record blocked signup CTA click analytics"""
        return self.request("POST", f"/v1/signup/declined", query=query, body=body, headers=headers, raw=raw)
    def get_v1_signup_gate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect current signup gate status"""
        return self.request("GET", f"/v1/signup/gate", query=query, body=body, headers=headers, raw=raw)
    def post_v1_signup_waitlist(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Join waitlist when signups are closed"""
        return self.request("POST", f"/v1/signup/waitlist", query=query, body=body, headers=headers, raw=raw)
    def post_v1_stripe_webhook(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Receive signed Stripe subscription lifecycle webhooks"""
        return self.request("POST", f"/v1/stripe/webhook", query=query, body=body, headers=headers, raw=raw)
    def get_v1_suite_status(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Inspect authenticated tenant and unified iso_suite_* bundle status"""
        return self.request("GET", f"/v1/suite/status", query=query, body=body, headers=headers, raw=raw)
