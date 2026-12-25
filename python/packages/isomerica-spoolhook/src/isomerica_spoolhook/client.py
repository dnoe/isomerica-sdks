"""Auto-generated zero-dependency Python client for spoolhook.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.spoolhook.dev'


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class SpoolHookClient:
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
        return self.request("GET", f"/v1/events/{urllib.parse.quote(str(event_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_feedback(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Submit public feature request or bug report"""
        return self.request("POST", f"/v1/feedback", query=query, body=body, headers=headers, raw=raw)
    def post_v1_in_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Ingest a JSON webhook (up to 256 KiB)"""
        return self.request("POST", f"/v1/in/{urllib.parse.quote(str(queue_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List configured push/pull queues"""
        return self.request("GET", f"/v1/queues", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a push or behind-NAT pull queue"""
        return self.request("POST", f"/v1/queues", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get queue configuration and circuit status"""
        return self.request("GET", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def patch_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update queue shaping, target URL, or paused_until maintenance hold"""
        return self.request("PATCH", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_queues_queue_id(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a queue and its pending deliveries"""
        return self.request("DELETE", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_ack(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Acknowledge a pull lease and immediately crypto-shred payload"""
        return self.request("POST", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/ack", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id_dlq(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List dead-lettered events"""
        return self.request("GET", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/dlq", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_dlq_replay(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Replay dead-lettered events back into active delivery"""
        return self.request("POST", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/dlq/replay", query=query, body=body, headers=headers, raw=raw)
    def get_v1_queues_queue_id_dlq_stats(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Aggregate dead-lettered event counts by status, error class, and age"""
        return self.request("GET", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/dlq/stats", query=query, body=body, headers=headers, raw=raw)
    def delete_v1_queues_queue_id_dlq_event_id(self, queue_id: str, event_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a dead-lettered event and clear its dedupe key"""
        return self.request("DELETE", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/dlq/{urllib.parse.quote(str(event_id), safe='')}", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_nack(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Negative-acknowledge a pull lease with backoff or dead-letter"""
        return self.request("POST", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/nack", query=query, body=body, headers=headers, raw=raw)
    def post_v1_queues_queue_id_pull(self, queue_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Long-poll a batch of encrypted webhooks from behind NAT"""
        return self.request("POST", f"/v1/queues/{urllib.parse.quote(str(queue_id), safe='')}/pull", query=query, body=body, headers=headers, raw=raw)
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
