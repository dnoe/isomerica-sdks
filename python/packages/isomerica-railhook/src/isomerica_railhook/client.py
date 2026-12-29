"""Auto-generated zero-dependency Python client for railhook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.railhook.dev'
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


class RailHookClient:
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

    def decode_aeitag_get(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Decode 128-bit (32 hex) AAR S-918 passive RFID tag via query parameter"""
        return self.request("GET", f"/v1/aei/decode", query=query, body=body, headers=headers, raw=raw)
    def decode_aeitag_post(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Decode 128-bit (32 hex) AAR S-918 passive RFID tag via body"""
        return self.request("POST", f"/v1/aei/decode", query=query, body=body, headers=headers, raw=raw)
    def create_checkout_session_get(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to Stripe Checkout session (gated by lab.isomerica.net)"""
        return self.request("GET", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def create_checkout_session(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create Stripe Checkout session (gated by lab.isomerica.net)"""
        return self.request("POST", f"/v1/billing/checkout", query=query, body=body, headers=headers, raw=raw)
    def create_billing_portal_session_get(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Redirect to Stripe Customer Portal session"""
        return self.request("GET", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def create_billing_portal_session(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create Stripe Customer Portal session"""
        return self.request("POST", f"/v1/billing/portal", query=query, body=body, headers=headers, raw=raw)
    def analyze_clmdemurrage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Parse CLM batch and compute constructive vs actual placement demurrage clocks"""
        return self.request("POST", f"/v1/clm/demurrage", query=query, body=body, headers=headers, raw=raw)
    def demo_aeiget(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public AAR S-918 AEI RFID tag decoder demo"""
        return self.request("GET", f"/v1/demo/aei", query=query, body=body, headers=headers, raw=raw)
    def demo_aeipost(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public AAR S-918 AEI RFID tag decoder demo (POST, max 256 KiB)"""
        return self.request("POST", f"/v1/demo/aei", query=query, body=body, headers=headers, raw=raw)
    def demo_demurrage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public CLM demurrage clock debugger demo (max 256 KiB)"""
        return self.request("POST", f"/v1/demo/demurrage", query=query, body=body, headers=headers, raw=raw)
    def demo_evnget(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public UIC 12-digit EVN Luhn validator demo"""
        return self.request("GET", f"/v1/demo/evn", query=query, body=body, headers=headers, raw=raw)
    def demo_evnpost(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public UIC 12-digit EVN Luhn validator demo (POST, max 256 KiB)"""
        return self.request("POST", f"/v1/demo/evn", query=query, body=body, headers=headers, raw=raw)
    def demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Public rate-limited rail inspection demo (max 256 KiB)"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def validate_evnget(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Validate and decode 12-digit UIC European Vehicle Number (Luhn) via query parameter"""
        return self.request("GET", f"/v1/evn/validate", query=query, body=body, headers=headers, raw=raw)
    def validate_evnpost(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Validate and decode 12-digit UIC European Vehicle Number (Luhn) via body"""
        return self.request("POST", f"/v1/evn/validate", query=query, body=body, headers=headers, raw=raw)
    def parse_rail(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Auto-detect and parse CLM, AEI tag/consist, EVN, Rail X12, or EU TEL TSI XML"""
        return self.request("POST", f"/v1/parse", query=query, body=body, headers=headers, raw=raw)
    def issue_receipt(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue Ed25519 isomerica.receipt/v1 certificate"""
        return self.request("POST", f"/v1/receipts/issue", query=query, body=body, headers=headers, raw=raw)
    def verify_receipt(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify Ed25519 isomerica.receipt/v1 certificate"""
        return self.request("POST", f"/v1/receipts/verify", query=query, body=body, headers=headers, raw=raw)
    def redact_rail_payload(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Authenticated byte-preserving shipper/consignee/city/rate PII redaction (1 unit)"""
        return self.request("POST", f"/v1/redact", query=query, body=body, headers=headers, raw=raw)
    def list_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List inbound HTTP/SMTP webhook routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def create_route(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create inbound HTTP/SMTP route (rh_* token)"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def delete_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an inbound webhook route"""
        return self.request("DELETE", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def list_sftppull_sources(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List Managed SFTP Pull sources"""
        return self.request("GET", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def create_sftppull_source(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a Managed SFTP Pull source synced with sftppoller"""
        return self.request("POST", f"/v1/sftp/pull-sources", query=query, body=body, headers=headers, raw=raw)
    def probe_sftphost_key(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Probe and return SHA-256 SSH host key fingerprints for a partner SFTP server"""
        return self.request("POST", f"/v1/sftp/pull-sources/probe-hostkey", query=query, body=body, headers=headers, raw=raw)
    def get_sftppull_source(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get Managed SFTP Pull source details and recent runs"""
        return self.request("GET", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def update_sftppull_source(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update mutable Managed SFTP Pull source fields"""
        return self.request("PATCH", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_sftppull_source(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a Managed SFTP Pull source from both railhook and sftppoller"""
        return self.request("DELETE", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def pause_sftppull_source(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Pause a Managed SFTP Pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/pause", query=query, body=body, headers=headers, raw=raw)
    def poll_sftppull_source_now(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Trigger an immediate synchronous poll on a pull source"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/poll-now", query=query, body=body, headers=headers, raw=raw)
    def promote_sftppull_source_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Promote the pending rotated SSH key to active"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/promote-key", query=query, body=body, headers=headers, raw=raw)
    def rotate_sftppull_source_key(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate a pending SSH key version for zero-downtime rotation"""
        return self.request("POST", f"/v1/sftp/pull-sources/{_encode_path_segment(id, 'id')}/rotate-key", query=query, body=body, headers=headers, raw=raw)
    def signup_sandbox(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Request a free Sandbox API key via email (gated by lab.isomerica.net)"""
        return self.request("POST", f"/v1/signup", query=query, body=body, headers=headers, raw=raw)
    def audit_teltsi(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Audit EU TEL TSI Reg (EU) 2026/253 and eFTI 2027 readiness"""
        return self.request("POST", f"/v1/teltsi/audit", query=query, body=body, headers=headers, raw=raw)
    def get_usage(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Current billing period usage and exact millicent estimate"""
        return self.request("GET", f"/v1/usage", query=query, body=body, headers=headers, raw=raw)
    def set_spend_cap(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Set hard monthly spend cap in cents and optional alert webhook URL"""
        return self.request("PUT", f"/v1/usage/cap", query=query, body=body, headers=headers, raw=raw)
    def validate_rail(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Strict validation returning 422 on structural errors"""
        return self.request("POST", f"/v1/validate", query=query, body=body, headers=headers, raw=raw)
    def synthesize_x12_ack(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Synthesize X12 997 or 999 acknowledgment from Rail X12 payload"""
        return self.request("POST", f"/v1/x12/ack", query=query, body=body, headers=headers, raw=raw)
