"""HMAC-SHA256 webhook signature verification for edifacthook.dev."""

from __future__ import annotations

import hmac
import hashlib
import re
import time
from typing import Mapping, Optional, Union

SIGNATURE_HEADERS = ('x-edifacthook-signature', 'x-hook-signature', 'x-webhook-signature')
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def verify_hook_signature(
    raw_body: Union[bytes, str],
    headers: Mapping[str, str],
    secret: str,
    tolerance_sec: int = 300,
    now_unix: Optional[int] = None,
) -> bool:
    if not secret:
        return False
    norm = {k.lower(): v.strip() for k, v in (headers or {}).items() if isinstance(v, str)}
    raw_sig = ""
    for hdr in SIGNATURE_HEADERS:
        if hdr in norm and norm[hdr]:
            raw_sig = norm[hdr]
            break
    if not raw_sig:
        return False

    ts = ""
    v1 = ""
    if "t=" in raw_sig and "v1=" in raw_sig:
        parts = {}
        for seg in raw_sig.split(","):
            if "=" in seg:
                k, v = seg.split("=", 1)
                parts[k.strip()] = v.strip()
        ts = parts.get("t", "")
        v1 = parts.get("v1", "").lower()
    else:
        cand = raw_sig.removeprefix("sha256=").removeprefix("SHA256=").strip().lower()
        ts = norm.get("x-hook-timestamp") or norm.get("x-webhook-timestamp") or ""
        if _HEX64.match(cand):
            v1 = cand

    if not ts or not v1 or not _HEX64.match(v1):
        return False
    try:
        ts_num = int(ts)
    except ValueError:
        return False
    now = int(time.time()) if now_unix is None else int(now_unix)
    if tolerance_sec > 0 and abs(now - ts_num) > tolerance_sec:
        return False
    body_bytes = raw_body.encode("utf-8") if isinstance(raw_body, str) else bytes(raw_body)
    expected = hmac.new(secret.encode("utf-8"), ts.encode("utf-8") + b"." + body_bytes, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, v1)
