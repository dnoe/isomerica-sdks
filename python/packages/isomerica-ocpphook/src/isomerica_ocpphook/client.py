"""Auto-generated zero-dependency Python client for ocpphook.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = 'https://api.ocpphook.dev'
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


class OcppHookClient:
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
        """Liveness and service version health check"""
        return self.request("GET", f"/healthz", query=query, body=body, headers=headers, raw=raw)
    def create_sandbox_key_auth_alias(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Issue free 2-charger sandbox API key"""
        return self.request("POST", f"/v1/auth/sandbox-key", query=query, body=body, headers=headers, raw=raw)
    def get_billing_bridge(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get tenant Stripe EV session billing bridge tariff config (redacted)"""
        return self.request("GET", f"/v1/billing-bridge", query=query, body=body, headers=headers, raw=raw)
    def put_billing_bridge(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Configure tenant Stripe EV session billing bridge rates and encrypted Stripe key (paid plans)"""
        return self.request("PUT", f"/v1/billing-bridge", query=query, body=body, headers=headers, raw=raw)
    def delete_billing_bridge(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete tenant Stripe EV session billing bridge config"""
        return self.request("DELETE", f"/v1/billing-bridge", query=query, body=body, headers=headers, raw=raw)
    def charge_evsession(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rate an EV charging session (Wh/OCMF/frame) and optionally dispatch to Stripe (paid plans)"""
        return self.request("POST", f"/v1/billing-bridge/charge", query=query, body=body, headers=headers, raw=raw)
    def manage_ocpiaddon(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Attach, update, or remove the OCPI 2.2.1 Roaming add-on (+$49/mo + $25/mo extra partner) or start standalone ocpi_only checkout"""
        return self.request("POST", f"/v1/billing/addons/ocpi", query=query, body=body, headers=headers, raw=raw)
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
    def list_charger_statuses(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List live WebSocket ONLINE/OFFLINE presence for all tenant chargers"""
        return self.request("GET", f"/v1/chargers/status", query=query, body=body, headers=headers, raw=raw)
    def update_charger(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate charger Basic Auth password or metadata"""
        return self.request("PATCH", f"/v1/chargers/{_encode_path_segment(cp_id, 'cp_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_charger(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete registered Charge Point ID"""
        return self.request("DELETE", f"/v1/chargers/{_encode_path_segment(cp_id, 'cp_id')}", query=query, body=body, headers=headers, raw=raw)
    def send_charger_call(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send serialized unified or raw downlink OCPP CALL"""
        return self.request("POST", f"/v1/chargers/{_encode_path_segment(cp_id, 'cp_id')}/call", query=query, body=body, headers=headers, raw=raw)
    def get_charger_setup(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get vendor provisioning steps, QR matrix, and live WebSocket status for one charger"""
        return self.request("GET", f"/v1/chargers/{_encode_path_segment(cp_id, 'cp_id')}/setup", query=query, body=body, headers=headers, raw=raw)
    def get_charger_status(self, cp_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Live volatile-RAM charger WebSocket status"""
        return self.request("GET", f"/v1/chargers/{_encode_path_segment(cp_id, 'cp_id')}/status", query=query, body=body, headers=headers, raw=raw)
    def demo_billing_simulate(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Simulate exact int64 EV charging session billing and Stripe PaymentIntent/MeterEvent payload"""
        return self.request("POST", f"/v1/demo/billing/simulate", query=query, body=body, headers=headers, raw=raw)
    def demo_inspect(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated virtual charger / RPC inspector endpoint"""
        return self.request("POST", f"/v1/demo/inspect", query=query, body=body, headers=headers, raw=raw)
    def demo_verify_ocmf(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Unauthenticated Eichrecht OCMF signature & energy delta verifier (20 req/min)"""
        return self.request("POST", f"/v1/demo/ocmf", query=query, body=body, headers=headers, raw=raw)
    def demo_pn_csign(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Sign an ISO 15118 Plug & Charge CSR with an ephemeral sandbox V2G Sub-CA"""
        return self.request("POST", f"/v1/demo/pnc/sign", query=query, body=body, headers=headers, raw=raw)
    def demo_pricing(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Calculate monthly bill breakdown for a plan and charger count"""
        return self.request("GET", f"/v1/demo/pricing", query=query, body=body, headers=headers, raw=raw)
    def demo_setup_wizard(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Generate vendor-specific OCPP WebSocket provisioning instructions and QR code matrix"""
        return self.request("GET", f"/v1/demo/setup-wizard", query=query, body=body, headers=headers, raw=raw)
    def sync_idtags(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Sync up to 50,000 SHA-256(idTag) tokens for edge Authorize fallback"""
        return self.request("PUT", f"/v1/id-tags", query=query, body=body, headers=headers, raw=raw)
    def delete_idtag(self, sha256_hex: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete pre-hashed idTag token"""
        return self.request("DELETE", f"/v1/id-tags/{_encode_path_segment(sha256_hex, 'sha256_hex')}", query=query, body=body, headers=headers, raw=raw)
    def list_load_groups(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List dynamic site load-balancing groups (Network / Scale)"""
        return self.request("GET", f"/v1/load-groups", query=query, body=body, headers=headers, raw=raw)
    def create_load_group(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create a dynamic site load-balancing group (Network / Scale)"""
        return self.request("POST", f"/v1/load-groups", query=query, body=body, headers=headers, raw=raw)
    def get_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get a load group"""
        return self.request("GET", f"/v1/load-groups/{_encode_path_segment(group_id, 'group_id')}", query=query, body=body, headers=headers, raw=raw)
    def update_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update a load group"""
        return self.request("PUT", f"/v1/load-groups/{_encode_path_segment(group_id, 'group_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete a load group"""
        return self.request("DELETE", f"/v1/load-groups/{_encode_path_segment(group_id, 'group_id')}", query=query, body=body, headers=headers, raw=raw)
    def rebalance_load_group(self, group_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Compute water-filling site power limits and dispatch OCPP SetChargingProfile"""
        return self.request("POST", f"/v1/load-groups/{_encode_path_segment(group_id, 'group_id')}/rebalance", query=query, body=body, headers=headers, raw=raw)
    def normalize_frame(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Stateless OCPP 1.6-J / 2.0.1 frame normalization and trace linting"""
        return self.request("POST", f"/v1/normalize", query=query, body=body, headers=headers, raw=raw)
    def verify_ocmf(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Verify German Eichrecht OCMF ECDSA signed metering frame (paid plans)"""
        return self.request("POST", f"/v1/ocmf/verify", query=query, body=body, headers=headers, raw=raw)
    def get_ocpiconfig(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get OCPI 2.2.1 CPO identity, open-data feed flag, and ZDR pull proxy settings"""
        return self.request("GET", f"/v1/ocpi/config", query=query, body=body, headers=headers, raw=raw)
    def update_ocpiconfig(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update OCPI 2.2.1 CPO identity, open-data feed flag, and ZDR pull proxy webhook"""
        return self.request("PUT", f"/v1/ocpi/config", query=query, body=body, headers=headers, raw=raw)
    def emit_ocpi(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Emit OCPI 2.2.1 Location, Session, or CDR object from exact integer EVSE units"""
        return self.request("POST", f"/v1/ocpi/emit", query=query, body=body, headers=headers, raw=raw)
    def list_ocpilocations(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List static OCPI 2.2.1 locations and EVSE-to-cp_id mappings"""
        return self.request("GET", f"/v1/ocpi/locations", query=query, body=body, headers=headers, raw=raw)
    def upsert_ocpilocation(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create or update an OCPI 2.2.1 location and EVSE-to-cp_id mapping"""
        return self.request("PUT", f"/v1/ocpi/locations", query=query, body=body, headers=headers, raw=raw)
    def get_ocpilocation(self, location_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get one OCPI location mapping"""
        return self.request("GET", f"/v1/ocpi/locations/{_encode_path_segment(location_id, 'location_id')}", query=query, body=body, headers=headers, raw=raw)
    def put_ocpilocation_by_id(self, location_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Upsert an OCPI location by ID"""
        return self.request("PUT", f"/v1/ocpi/locations/{_encode_path_segment(location_id, 'location_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_ocpilocation(self, location_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an OCPI location mapping"""
        return self.request("DELETE", f"/v1/ocpi/locations/{_encode_path_segment(location_id, 'location_id')}", query=query, body=body, headers=headers, raw=raw)
    def list_ocpipartners(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List OCPI 2.2.1 roaming partners and quota"""
        return self.request("GET", f"/v1/ocpi/partners", query=query, body=body, headers=headers, raw=raw)
    def create_ocpipartner(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create an OCPI 2.2.1 partner and mint one-time TOKEN_A"""
        return self.request("POST", f"/v1/ocpi/partners", query=query, body=body, headers=headers, raw=raw)
    def get_ocpipartner(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get OCPI partner status and push counters"""
        return self.request("GET", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}", query=query, body=body, headers=headers, raw=raw)
    def update_ocpipartner(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update OCPI partner display name or realtime Authorize flag"""
        return self.request("PATCH", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_ocpipartner(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete OCPI partner and revoke tokens"""
        return self.request("DELETE", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}", query=query, body=body, headers=headers, raw=raw)
    def connect_ocpipartner(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Initiate outbound OCPI 2.2.1 credentials handshake using partner versions_url and token_a"""
        return self.request("POST", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}/connect", query=query, body=body, headers=headers, raw=raw)
    def rotate_ocpipartner_token(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Rotate OCPI partner handshake TOKEN_A"""
        return self.request("POST", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}/rotate", query=query, body=body, headers=headers, raw=raw)
    def sync_ocpipartner(self, partner_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Push all published locations and tariffs to an active OCPI partner"""
        return self.request("POST", f"/v1/ocpi/partners/{_encode_path_segment(partner_id, 'partner_id')}/sync", query=query, body=body, headers=headers, raw=raw)
    def list_ocpitariffs(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List static OCPI 2.2.1 tariffs"""
        return self.request("GET", f"/v1/ocpi/tariffs", query=query, body=body, headers=headers, raw=raw)
    def upsert_ocpitariff(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Validate and upsert an OCPI 2.2.1 tariff and push to active partners"""
        return self.request("PUT", f"/v1/ocpi/tariffs", query=query, body=body, headers=headers, raw=raw)
    def get_ocpitariff(self, tariff_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get one OCPI tariff"""
        return self.request("GET", f"/v1/ocpi/tariffs/{_encode_path_segment(tariff_id, 'tariff_id')}", query=query, body=body, headers=headers, raw=raw)
    def put_ocpitariff_by_id(self, tariff_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Upsert an OCPI tariff by ID"""
        return self.request("PUT", f"/v1/ocpi/tariffs/{_encode_path_segment(tariff_id, 'tariff_id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_ocpitariff(self, tariff_id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete an OCPI tariff"""
        return self.request("DELETE", f"/v1/ocpi/tariffs/{_encode_path_segment(tariff_id, 'tariff_id')}", query=query, body=body, headers=headers, raw=raw)
    def sign_pn_ccsr(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Sign an ISO 15118 Plug & Charge CSR and optionally push CertificateSigned to a live charger (paid plans)"""
        return self.request("POST", f"/v1/pnc/sign-csr", query=query, body=body, headers=headers, raw=raw)
    def list_routes(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """List webhook routes"""
        return self.request("GET", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def create_route(self, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Create HMAC-SHA256 webhook and Authorize callout route"""
        return self.request("POST", f"/v1/routes", query=query, body=body, headers=headers, raw=raw)
    def get_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Get route"""
        return self.request("GET", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def update_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Update route"""
        return self.request("PATCH", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def delete_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Delete route"""
        return self.request("DELETE", f"/v1/routes/{_encode_path_segment(id, 'id')}", query=query, body=body, headers=headers, raw=raw)
    def test_route(self, id: str, query: Optional[Dict[str, Any]] = None, body: Any = None, headers: Optional[Dict[str, str]] = None, raw: bool = False) -> Any:
        """Send signed ocpphook.event/v1 test webhook"""
        return self.request("POST", f"/v1/routes/{_encode_path_segment(id, 'id')}/test", query=query, body=body, headers=headers, raw=raw)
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
