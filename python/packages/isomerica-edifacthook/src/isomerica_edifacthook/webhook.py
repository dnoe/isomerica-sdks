"""HMAC-SHA256 webhook signature verification for edifacthook.dev."""

from __future__ import annotations

import hmac
import hashlib
import re
import time
from typing import List, Mapping, Optional, Tuple, Union

SIGNATURE_HEADERS = ('x-edifacthook-signature', 'x-hook-signature', 'x-webhook-signature')
_HEX64 = re.compile(r"^[0-9a-f]{64}$")
_STRICT_INT_TS = re.compile(r"^[1-9][0-9]*$")


def _parse_candidates(raw_sig: str, fallback_ts: str) -> List[Tuple[str, List[str]]]:
    if not raw_sig:
        return []
    if "t=" in raw_sig and "v1=" in raw_sig:
        ts = ""
        v1_list: List[str] = []
        for seg in raw_sig.split(","):
            if "=" not in seg:
                continue
            k, v = seg.split("=", 1)
            k = k.strip()
            v = v.strip()
            if k == "t" and not ts:
                ts = v
            elif k == "v1" and v:
                low = v.lower()
                if _HEX64.match(low):
                    v1_list.append(low)
        if ts and _STRICT_INT_TS.match(ts) and v1_list:
            return [(ts, v1_list)]
        return []
    cand = raw_sig.removeprefix("sha256=").removeprefix("SHA256=").strip().lower()
    fts = fallback_ts.strip()
    if fts and _STRICT_INT_TS.match(fts) and _HEX64.match(cand):
        return [(fts, [cand])]
    return []


def verify_hook_signature(
    raw_body: Union[bytes, str],
    headers: Mapping[str, str],
    secret: str,
    tolerance_sec: int = 300,
    now_unix: Optional[int] = None,
) -> bool:
    if isinstance(tolerance_sec, bool) or tolerance_sec < 0:
        raise ValueError("tolerance_sec must be >= 0")
    if not secret:
        return False
    norm = {k.lower(): v.strip() for k, v in (headers or {}).items() if isinstance(v, str)}
    fallback_ts = norm.get("x-hook-timestamp") or norm.get("x-webhook-timestamp") or ""
    candidates: List[Tuple[str, List[str]]] = []
    for hdr in SIGNATURE_HEADERS:
        val = norm.get(hdr)
        if val:
            candidates.extend(_parse_candidates(val, fallback_ts))
    if not candidates:
        return False

    now = int(time.time()) if now_unix is None else int(now_unix)
    body_bytes = raw_body.encode("utf-8") if isinstance(raw_body, str) else bytes(raw_body)
    matched = False
    for ts, v1_list in candidates:
        ts_num = int(ts)
        if abs(now - ts_num) > tolerance_sec:
            continue
        expected = hmac.new(secret.encode("utf-8"), ts.encode("utf-8") + b"." + body_bytes, hashlib.sha256).hexdigest()
        for v1 in v1_list:
            if hmac.compare_digest(expected, v1):
                matched = True
    return matched
