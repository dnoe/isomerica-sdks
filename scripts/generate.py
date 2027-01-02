#!/usr/bin/env python3
"""Generate typed zero-dep TypeScript & Python SDKs, Make.com blueprints, and Zapier
Platform CLI definitions for all isomerica *hook.dev services from /openapi.json.
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SERVICES = [
    ("record88", "Record88", "X-Record88-Signature", "BAI2 / MT940 / camt.053 / ACH & pain.001 banking webhooks"),
    ("zughook", "ZugHook", "X-ZugHook-Signature", "ZUGFeRD 2.5 / XRechnung / EU e-invoicing & DATEV API"),
    ("as2hook", "AS2Hook", "X-AS2Hook-Signature", "Managed AS2 trading partner gateway & MDN audit API"),
    ("x12hook", "X12Hook", "X-X12Hook-Signature", "ANSI X12 EDI parsing, generation, 997/999 acks & GS1-128 labels"),
    ("cargohook", "CargoHook", "X-CargoHook-Signature", "IATA Cargo-IMP / ONE Record air freight EDI API"),
    ("edifacthook", "EdifactHook", "X-EdifactHook-Signature", "UN/EDIFACT parsing, DCSA conversion & CONTRL/APERAK acks"),
    ("gpshook", "GpsHook", "X-GpsHook-Signature", "GPS fleet tracker telemetry & derived event webhooks"),
    ("ledeshook", "LedesHook", "X-LedesHook-Signature", "LEDES 1998B/2000/XML legal e-billing validation & conversion"),
    ("ocpphook", "OcppHook", "X-OcppHook-Signature", "OCPP 1.6J/2.0.1 EV charger gateway & session webhooks"),
    ("cxmlhook", "CxmlHook", "X-CxmlHook-Signature", "cXML 1.2 & SAP OCI PunchOut, PO, ASN & Invoice gateway"),
    ("xerhook", "XerHook", "X-XerHook-Signature", "Primavera P6 .xer schedule parsing, diffing & DCMA 14-point audit"),
    ("spoolhook", "SpoolHook", "X-SpoolHook-Signature", "Zero-custody durable webhook queue, FIFO ordering & DLQ replay"),
    ("sievehook", "SieveHook", "X-SieveHook-Signature", "Inbound webhook signature verification, dedup & filtering"),
    ("maphook", "MapHook", "X-MapHook-Signature", "Zero-float declarative JSON transformation & fan-out API"),
    ("joinhook", "JoinHook", "X-JoinHook-Signature", "Stateful multi-webhook join barriers & exception resolution"),
    ("epcishook", "EpcisHook", "X-EPCISHook-Signature", "GS1 EPCIS 2.0/1.2 XML & JSON-LD supply-chain event webhooks"),
    ("railhook", "RailHook", "X-RailHook-Signature", "Rail EDI 404/417/CLM, AEI tag decode & EVN validation webhooks"),
    ("dpphook", "DPPHook", "X-DPPHook-Signature", "EU Battery Passport (Reg (EU) 2023/1542) & ESPR DPP validator, role splitter & QR API"),
]

# Services whose production API is served on the apex domain (no api.<slug>.dev host).
APEX_ONLY_SERVICES = {"record88"}

# Services that participate in unified iso_suite_* pipeline auth and expose /v1/suite/status.
SUITE_AUTH_SERVICES = {"sievehook", "maphook", "joinhook", "spoolhook", "dpphook"}

# Non-/v1/ protocol and discovery paths that SDKs should expose.
NON_V1_ALLOWED_EXACT = {"/healthz", "/.well-known/receipt-keys.json"}
NON_V1_ALLOWED_PREFIXES = ("/as2/", "/one-record/", "/ingest/")

# Substrings excluded from Make.com blueprints and Zapier Platform CLI action generation.
CONNECTOR_EXCLUDED_SUBSTRINGS = (
    "/auth/",
    "/keys/",
    "/signup",
    "/billing/",
    "/account/",
    "/shares",
    "/receipts/issue",
    "/demo/",
    "/feedback",
    "/playground/",
    "/stripe/",
    "/waitlist",
    "/sandbox/key",
    "/tenant/keys",
    "/webhooks/stripe",
    "/rotate-password",
    "/rotate-secret",
    "/rotate-key",
    "/rotate-cert",
)

# Explicit data-plane primary endpoint for each service's Make.com blueprint.
PRIMARY_MAKE_ENDPOINTS: dict[str, tuple[str, str]] = {
    "record88": ("POST", "/v1/parse"),
    "zughook": ("POST", "/v1/parse"),
    "as2hook": ("POST", "/v1/stations/{{AS2HOOK_STATION_ID}}/send"),
    "x12hook": ("POST", "/v1/parse"),
    "cargohook": ("POST", "/v1/parse"),
    "edifacthook": ("POST", "/v1/parse"),
    "gpshook": ("POST", "/v1/decode"),
    "ledeshook": ("POST", "/v1/parse"),
    "ocpphook": ("POST", "/v1/normalize"),
    "cxmlhook": ("POST", "/v1/parse"),
    "xerhook": ("POST", "/v1/parse"),
    "spoolhook": ("POST", "/v1/in/{{SPOOLHOOK_QUEUE_ID}}"),
    "sievehook": ("POST", "/v1/in/{{SIEVEHOOK_ROUTE_ID}}"),
    "maphook": ("POST", "/v1/in/{{MAPHOOK_ROUTE_ID}}"),
    "joinhook": ("POST", "/v1/in/{{JOINHOOK_BARRIER_ID}}"),
    "epcishook": ("POST", "/v1/parse"),
    "railhook": ("POST", "/v1/parse"),
    "dpphook": ("POST", "/v1/validate"),
}

# Preferred Zapier create action ordering per service (filtered to existing safe ops).
ZAPIER_CREATE_PREFS: dict[str, list[str]] = {
    "record88": ["/v1/parse", "/v1/lint", "/v1/redact", "/v1/compile", "/v1/reconcile/returns"],
    "zughook": ["/v1/parse", "/v1/validate", "/v1/render", "/v1/export/datev", "/v1/verify"],
    "as2hook": ["/v1/stations", "/v1/loopback/sessions", "/v1/receipts/verify"],
    "x12hook": ["/v1/parse", "/v1/generate", "/v1/ack", "/v1/labels", "/v1/certifications"],
    "cargohook": ["/v1/parse", "/v1/audit", "/v1/convert", "/v1/generate", "/v1/timelines/stitch"],
    "edifacthook": ["/v1/parse", "/v1/generate", "/v1/ack", "/v1/routes", "/v1/receipts/verify"],
    "gpshook": ["/v1/decode", "/v1/devices", "/v1/geofences", "/v1/geofences/evaluate", "/v1/routes"],
    "ledeshook": ["/v1/parse", "/v1/validate", "/v1/autofix", "/v1/convert", "/v1/generate"],
    "ocpphook": ["/v1/normalize", "/v1/ocmf/verify", "/v1/chargers", "/v1/load-groups", "/v1/routes"],
    "cxmlhook": ["/v1/parse", "/v1/validate", "/v1/generate", "/v1/send", "/v1/routes"],
    "xerhook": ["/v1/parse", "/v1/validate", "/v1/diff", "/v1/convert", "/v1/sanitize"],
    "spoolhook": ["/v1/queues"],
    "sievehook": ["/v1/routes"],
    "maphook": ["/v1/routes", "/v1/sftp/inboxes"],
    "joinhook": ["/v1/barriers", "/v1/eval", "/v1/tolerance/evaluate"],
    "epcishook": ["/v1/parse", "/v1/convert", "/v1/decode", "/v1/routes", "/v1/receipts/verify"],
    "railhook": ["/v1/parse", "/v1/aei/decode", "/v1/evn/validate", "/v1/clm/demurrage", "/v1/redact"],
    "dpphook": ["/v1/validate", "/v1/split", "/v1/qr", "/v1/decode", "/v1/redact"],
}

HTTP_METHODS = ("get", "post", "put", "patch", "delete")


def default_api_url(slug: str) -> str:
    if slug in APEX_ONLY_SERVICES:
        return f"https://{slug}.dev"
    return f"https://api.{slug}.dev"


def fetch_spec(slug: str) -> dict:
    if slug in APEX_ONLY_SERVICES:
        urls = [f"https://{slug}.dev/openapi.json"]
    else:
        urls = [
            f"https://api.{slug}.dev/openapi.json",
            f"https://{slug}.dev/openapi.json",
        ]
    last_err = None
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "isomerica-sdk-generator/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status == 200:
                    data = json.loads(resp.read().decode("utf-8"))
                    if isinstance(data, dict) and data.get("paths"):
                        return normalize_spec_servers(slug, data)
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"failed fetching OpenAPI for {slug}: {last_err}")


def normalize_spec_servers(slug: str, spec: dict) -> dict:
    if slug in APEX_ONLY_SERVICES:
        canonical = default_api_url(slug)
        servers = spec.get("servers")
        if not isinstance(servers, list) or not servers:
            spec["servers"] = [{"url": canonical}]
        else:
            for srv in servers:
                if isinstance(srv, dict) and srv.get("url") == f"https://api.{slug}.dev":
                    srv["url"] = canonical
    return spec


def to_snake(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()
    if not s or s[0].isdigit():
        s = "op_" + s
    if s in {"from", "import", "class", "def", "return", "pass", "global", "async", "await", "del", "in", "is"}:
        s += "_op"
    return s


def to_camel(snake: str) -> str:
    parts = snake.split("_")
    out = parts[0] + "".join(p.capitalize() for p in parts[1:])
    if out in {"delete", "default", "import", "export", "function", "class", "return"}:
        out += "Op"
    return out


def is_included_spec_path(path: str) -> bool:
    if path.startswith("/v1/") or path in NON_V1_ALLOWED_EXACT:
        return True
    return any(path.startswith(pref) for pref in NON_V1_ALLOWED_PREFIXES)


def is_connector_safe_path(path: str) -> bool:
    low = path.lower()
    if not low.startswith("/v1/") or "{" in low:
        return False
    return not any(tok in low for tok in CONNECTOR_EXCLUDED_SUBSTRINGS)


def extract_ops(spec: dict) -> list[dict]:
    paths = spec.get("paths") or {}
    ops = []
    seen_names: set[str] = set()
    for path in sorted(paths.keys()):
        if not is_included_spec_path(path):
            continue
        item = paths[path]
        if not isinstance(item, dict):
            continue
        for method in HTTP_METHODS:
            raw_op = item.get(method)
            if not isinstance(raw_op, dict):
                continue
            raw_id = raw_op.get("operationId") or f"{method}_{path}"
            py_name = to_snake(raw_id)
            if py_name in seen_names:
                py_name = to_snake(f"{method}_{path}")
            idx = 2
            base_name = py_name
            while py_name in seen_names:
                py_name = f"{base_name}_{idx}"
                idx += 1
            seen_names.add(py_name)
            ts_name = to_camel(py_name)
            path_params = re.findall(r"\{([^}]+)\}", path)
            ops.append({
                "method": method.upper(),
                "path": path,
                "py_name": py_name,
                "ts_name": ts_name,
                "summary": str(raw_op.get("summary") or f"{method.upper()} {path}").replace("\n", " ").strip(),
                "path_params": path_params,
                "no_auth": isinstance(raw_op.get("security"), list) and len(raw_op.get("security")) == 0,
            })
    return ops


def server_url(spec: dict, slug: str) -> str:
    if slug in APEX_ONLY_SERVICES:
        return default_api_url(slug)
    servers = spec.get("servers") or []
    if servers and isinstance(servers[0], dict) and servers[0].get("url"):
        return str(servers[0]["url"]).rstrip("/")
    return default_api_url(slug)


def write_ts_package(slug: str, title: str, sig_hdr: str, desc: str, base_url: str, version: str, ops: list[dict], out_root: Path = ROOT) -> None:
    pkg_dir = out_root / "typescript" / "packages" / slug
    (pkg_dir / "src").mkdir(parents=True, exist_ok=True)
    (pkg_dir / "dist").mkdir(parents=True, exist_ok=True)

    pkg_json = {
        "name": f"@isomerica/{slug}",
        "version": version if re.match(r"^\d+\.\d+\.\d+", version) else "0.1.0",
        "description": desc,
        "type": "module",
        "license": "MIT",
        "main": "./dist/index.mjs",
        "types": "./dist/index.d.ts",
        "exports": {
            ".": {
                "types": "./dist/index.d.ts",
                "import": "./dist/index.mjs",
                "default": "./dist/index.mjs",
            }
        },
        "files": ["dist", "src", "README.md"],
        "repository": {
            "type": "git",
            "url": "https://github.com/dnoe/isomerica-sdks.git",
            "directory": f"typescript/packages/{slug}",
        },
        "homepage": f"https://{slug}.dev",
        "engines": {"node": ">=18.0.0"},
        "dependencies": {},
    }
    (pkg_dir / "package.json").write_text(json.dumps(pkg_json, indent=2) + "\n", encoding="utf-8")

    tsconfig = {
        "compilerOptions": {
            "target": "ES2022",
            "module": "ESNext",
            "moduleResolution": "bundler",
            "declaration": True,
            "strict": True,
            "outDir": "./dist",
            "rootDir": "./src",
        },
        "include": ["src"],
    }
    (pkg_dir / "tsconfig.json").write_text(json.dumps(tsconfig, indent=2) + "\n", encoding="utf-8")

    ts_methods = []
    mjs_methods = []
    dts_methods = []
    for op in ops:
        m = op["ts_name"]
        doc = op["summary"].replace("*/", "* /")
        path_tpl = op["path"]
        for p in op["path_params"]:
            pp_expr = "pathParams." + to_camel(to_snake(p))
            path_tpl = path_tpl.replace("{" + p + "}", f"${{encodePathSegment({pp_expr}, {json.dumps(p)})}}")
        has_path = len(op["path_params"]) > 0
        pp_type = ""
        if has_path:
            fields = "; ".join(f"{to_camel(to_snake(p))}: string" for p in op["path_params"])
            pp_type = f"pathParams: {{ {fields} }}, "
        sig_args_ts = f"{pp_type}options?: RequestOptions"
        sig_args_mjs = "pathParams, options" if has_path else "options"
        if has_path:
            path_expr = f"`{path_tpl}`"
        else:
            path_expr = json.dumps(op["path"])
        ts_methods.append(f"""  /** {doc} */
  async {m}({sig_args_ts}): Promise<any> {{
    return this.request("{op['method']}", {path_expr}, options);
  }}""")
        mjs_methods.append(f"""  /** {doc} */
  async {m}({sig_args_mjs}) {{
    return this.request("{op['method']}", {path_expr}, options);
  }}""")
        dts_methods.append(f"  /** {doc} */\n  {m}({sig_args_ts}): Promise<any>;")

    sig_header_aliases = json.dumps([sig_hdr.lower(), "x-hook-signature", "x-webhook-signature"])

    ts_src = f"""// Auto-generated by scripts/generate.py for {slug}.dev (MIT License)
import {{ createHmac, timingSafeEqual }} from "node:crypto";

export const DEFAULT_BASE_URL = {json.dumps(base_url)};
export const DEFAULT_MAX_RESPONSE_BYTES = 50 * 1024 * 1024;
export const SIGNATURE_HEADERS = {sig_header_aliases} as const;

const STRICT_INT_TS = /^[1-9][0-9]*$/;
const HEX64 = /^[0-9a-f]{{64}}$/;
const CTRL_RE = /[\\x00-\\x1f\\x7f]/;
const BINARY_CT_PREFIXES = [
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
];

export interface ClientOptions {{
  apiKey?: string;
  baseUrl?: string;
  timeoutMs?: number;
  maxResponseBytes?: number;
  fetchImpl?: typeof fetch;
}}

export interface RequestOptions {{
  query?: Record<string, string | number | boolean | undefined>;
  body?: unknown;
  headers?: Record<string, string>;
  raw?: boolean;
}}

export class IsomericaAPIError extends Error {{
  readonly status: number;
  readonly body: unknown;
  constructor(status: number, message: string, body: unknown) {{
    super(message);
    this.name = "IsomericaAPIError";
    this.status = status;
    this.body = body;
  }}
}}

export interface VerifyOptions {{
  rawBody: string | Uint8Array;
  headers: Record<string, string | undefined>;
  secret: string;
  toleranceSec?: number;
  nowUnix?: number;
}}

function normalizeHeaders(h: Record<string, string | undefined>): Record<string, string> {{
  const out: Record<string, string> = Object.create(null);
  for (const [k, v] of Object.entries(h || {{}})) {{
    if (typeof v === "string") out[k.toLowerCase()] = v.trim();
  }}
  return out;
}}

function parseSignatureCandidates(raw: string, fallbackTs?: string): Array<{{ ts: string; v1List: string[] }}> {{
  if (!raw) return [];
  if (raw.includes("t=") && raw.includes("v1=")) {{
    let ts = "";
    const v1List: string[] = [];
    for (const seg of raw.split(",")) {{
      const eq = seg.indexOf("=");
      if (eq <= 0) continue;
      const k = seg.slice(0, eq).trim();
      const v = seg.slice(eq + 1).trim();
      if (k === "t" && !ts) {{
        ts = v;
      }} else if (k === "v1" && v) {{
        const low = v.toLowerCase();
        if (HEX64.test(low)) v1List.push(low);
      }}
    }}
    if (ts && STRICT_INT_TS.test(ts) && v1List.length > 0) {{
      return [{{ ts, v1List }}];
    }}
    return [];
  }}
  const sig = raw.replace(/^sha256=/i, "").trim().toLowerCase();
  const fts = (fallbackTs ?? "").trim();
  if (fts && STRICT_INT_TS.test(fts) && HEX64.test(sig)) {{
    return [{{ ts: fts, v1List: [sig] }}];
  }}
  return [];
}}

function collectCandidates(hdrs: Record<string, string>): Array<{{ ts: string; v1List: string[] }}> {{
  const fallbackTs = hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"] || "";
  const out: Array<{{ ts: string; v1List: string[] }}> = [];
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{
      out.push(...parseSignatureCandidates(hdrs[name], fallbackTs));
    }}
  }}
  return out;
}}

function bytesFromBody(rawBody: string | Uint8Array): Uint8Array {{
  return typeof rawBody === "string" ? new TextEncoder().encode(rawBody) : rawBody;
}}

function assertNonNegativeTolerance(toleranceSec: number | undefined): number {{
  const tol = toleranceSec === undefined ? 300 : toleranceSec;
  if (typeof tol !== "number" || !Number.isFinite(tol) || tol < 0) {{
    throw new RangeError("toleranceSec must be a finite number >= 0");
  }}
  return tol;
}}

export function verifyHookSignature(opts: VerifyOptions): boolean {{
  const tol = assertNonNegativeTolerance(opts.toleranceSec);
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  const candidates = collectCandidates(hdrs);
  if (candidates.length === 0) return false;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  const body = bytesFromBody(opts.rawBody);
  let matched = false;
  for (const cand of candidates) {{
    const tsNum = Number(cand.ts);
    if (!Number.isSafeInteger(tsNum) || Math.abs(now - tsNum) > tol) continue;
    const mac = createHmac("sha256", opts.secret);
    mac.update(cand.ts + ".");
    mac.update(body);
    const expected = Buffer.from(mac.digest("hex"), "utf8");
    for (const v1 of cand.v1List) {{
      const actual = Buffer.from(v1, "utf8");
      if (expected.length === actual.length && timingSafeEqual(expected, actual)) {{
        matched = true;
      }}
    }}
  }}
  return matched;
}}

export async function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean> {{
  const tol = assertNonNegativeTolerance(opts.toleranceSec);
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  const candidates = collectCandidates(hdrs);
  if (candidates.length === 0) return false;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  const enc = new TextEncoder();
  const body = bytesFromBody(opts.rawBody);
  const key = await crypto.subtle.importKey("raw", enc.encode(opts.secret), {{ name: "HMAC", hash: "SHA-256" }}, false, ["sign"]);
  let matched = false;
  for (const cand of candidates) {{
    const tsNum = Number(cand.ts);
    if (!Number.isSafeInteger(tsNum) || Math.abs(now - tsNum) > tol) continue;
    const prefix = enc.encode(cand.ts + ".");
    const msg = new Uint8Array(prefix.length + body.length);
    msg.set(prefix, 0);
    msg.set(body, prefix.length);
    const sigBuf = await crypto.subtle.sign("HMAC", key, msg);
    const hex = Array.from(new Uint8Array(sigBuf)).map((b) => b.toString(16).padStart(2, "0")).join("");
    for (const v1 of cand.v1List) {{
      if (hex.length !== v1.length) continue;
      let diff = 0;
      for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ v1.charCodeAt(i);
      if (diff === 0) matched = true;
    }}
  }}
  return matched;
}}

function encodePathSegment(value: string, name = "parameter"): string {{
  const s = String(value ?? "");
  if (!s || s === "." || s === ".." || s.includes("/") || s.includes("\\\\") || s.includes("?") || s.includes("#") || CTRL_RE.test(s)) {{
    throw new TypeError(`invalid path segment for ${{name}}`);
  }}
  return encodeURIComponent(s);
}}

function isBinaryContentType(ct: string): boolean {{
  const low = ct.split(";", 1)[0].trim().toLowerCase();
  return BINARY_CT_PREFIXES.some((p) => low === p || (p.endsWith("/") && low.startsWith(p)));
}}

async function readBytesBounded(res: Response, maxBytes: number): Promise<Uint8Array> {{
  const clHeader = res.headers.get("content-length");
  if (clHeader) {{
    const cl = Number(clHeader);
    if (Number.isFinite(cl) && cl > maxBytes) {{
      throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
    }}
  }}
  if (res.body && typeof res.body.getReader === "function") {{
    const reader = res.body.getReader();
    const chunks: Uint8Array[] = [];
    let total = 0;
    try {{
      while (true) {{
        const {{ done, value }} = await reader.read();
        if (done) break;
        if (value) {{
          total += value.byteLength;
          if (total > maxBytes) {{
            await reader.cancel().catch(() => {{}});
            throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
          }}
          chunks.push(value);
        }}
      }}
    }} finally {{
      reader.releaseLock?.();
    }}
    const out = new Uint8Array(total);
    let offset = 0;
    for (const c of chunks) {{
      out.set(c, offset);
      offset += c.byteLength;
    }}
    return out;
  }}
  const buf = new Uint8Array(await res.arrayBuffer());
  if (buf.byteLength > maxBytes) {{
    throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
  }}
  return buf;
}}

export class {title}Client {{
  private readonly apiKey: string;
  private readonly baseUrl: string;
  private readonly baseOrigin: string;
  private readonly timeoutMs: number;
  private readonly maxResponseBytes: number;
  private readonly fetchImpl: typeof fetch;

  constructor(opts: ClientOptions = {{}}) {{
    const apiKey = opts.apiKey ?? "";
    if (/[\\r\\n\\x00]/.test(apiKey)) {{
      throw new TypeError("apiKey must not contain CR, LF, or NUL characters");
    }}
    this.apiKey = apiKey;
    const rawBase = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\\/+$/, "");
    const parsedBase = new URL(rawBase);
    if (parsedBase.protocol !== "https:" && parsedBase.protocol !== "http:") {{
      throw new TypeError("baseUrl must use http:// or https://");
    }}
    if (parsedBase.username || parsedBase.password || parsedBase.search || parsedBase.hash) {{
      throw new TypeError("baseUrl must not include userinfo, query, or fragment");
    }}
    this.baseUrl = rawBase;
    this.baseOrigin = parsedBase.origin;
    this.timeoutMs = opts.timeoutMs ?? 30000;
    const maxBytes = opts.maxResponseBytes ?? DEFAULT_MAX_RESPONSE_BYTES;
    if (!Number.isFinite(maxBytes) || maxBytes <= 0) {{
      throw new RangeError("maxResponseBytes must be > 0");
    }}
    this.maxResponseBytes = Math.floor(maxBytes);
    this.fetchImpl = opts.fetchImpl ?? globalThis.fetch;
  }}

  async request(method: string, path: string, options: RequestOptions = {{}}): Promise<any> {{
    if (typeof path !== "string" || !path.startsWith("/") || path.startsWith("//") || path.includes("\\\\") || CTRL_RE.test(path)) {{
      throw new TypeError("path must be a relative path starting with a single '/'");
    }}
    const url = new URL(this.baseUrl + path);
    if (url.origin !== this.baseOrigin || url.username || url.password) {{
      throw new TypeError("resolved URL origin does not match baseUrl");
    }}
    if (options.query) {{
      for (const [k, v] of Object.entries(options.query)) {{
        if (v !== undefined) url.searchParams.set(k, String(v));
      }}
    }}
    const headers: Record<string, string> = Object.create(null);
    if (options.headers) {{
      for (const [k, v] of Object.entries(options.headers)) {{
        if (typeof v === "string") headers[k] = v;
      }}
    }}
    const hasAuth = Object.keys(headers).some((k) => k.toLowerCase() === "authorization");
    if (this.apiKey && !hasAuth) {{
      headers["Authorization"] = `Bearer ${{this.apiKey}}`;
    }}
    let body: BodyInit | undefined;
    if (options.body !== undefined) {{
      if (typeof options.body === "string" || options.body instanceof Uint8Array) {{
        body = options.body;
      }} else {{
        const hasCT = Object.keys(headers).some((k) => k.toLowerCase() === "content-type");
        if (!hasCT) headers["Content-Type"] = "application/json";
        body = JSON.stringify(options.body);
      }}
    }}
    const res = await this.fetchImpl(url.toString(), {{
      method,
      headers,
      body,
      redirect: "error",
      signal: AbortSignal.timeout(this.timeoutMs),
    }});
    if (res.status >= 300 && res.status < 400) {{
      throw new IsomericaAPIError(res.status, `HTTP ${{res.status}} redirect rejected`, null);
    }}
    const ct = res.headers.get("content-type") ?? "";
    const rawBytes = await readBytesBounded(res, this.maxResponseBytes);
    if (!res.ok) {{
      const text = new TextDecoder("utf-8").decode(rawBytes);
      let parsed: unknown = text;
      if (ct.toLowerCase().includes("application/json")) {{
        try {{ parsed = JSON.parse(text); }} catch {{ parsed = text; }}
      }}
      const msg = (parsed && typeof parsed === "object" && "error" in parsed && String((parsed as any).error)) || `HTTP ${{res.status}}`;
      throw new IsomericaAPIError(res.status, msg, parsed);
    }}
    if (options.raw || isBinaryContentType(ct)) {{
      return rawBytes;
    }}
    const text = new TextDecoder("utf-8").decode(rawBytes);
    if (ct.toLowerCase().includes("application/json")) {{
      try {{ return JSON.parse(text); }} catch {{ return null; }}
    }}
    return text;
  }}

{chr(10).join(ts_methods)}
}}
"""
    (pkg_dir / "src" / "index.ts").write_text(ts_src, encoding="utf-8")

    mjs_src = f"""// Auto-generated by scripts/generate.py for {slug}.dev (MIT License)
import {{ createHmac, timingSafeEqual }} from "node:crypto";

export const DEFAULT_BASE_URL = {json.dumps(base_url)};
export const DEFAULT_MAX_RESPONSE_BYTES = 50 * 1024 * 1024;
export const SIGNATURE_HEADERS = {sig_header_aliases};

const STRICT_INT_TS = /^[1-9][0-9]*$/;
const HEX64 = /^[0-9a-f]{{64}}$/;
const CTRL_RE = /[\\x00-\\x1f\\x7f]/;
const BINARY_CT_PREFIXES = [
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
];

export class IsomericaAPIError extends Error {{
  constructor(status, message, body) {{
    super(message);
    this.name = "IsomericaAPIError";
    this.status = status;
    this.body = body;
  }}
}}

function normalizeHeaders(h) {{
  const out = Object.create(null);
  for (const [k, v] of Object.entries(h || {{}})) {{
    if (typeof v === "string") out[k.toLowerCase()] = v.trim();
  }}
  return out;
}}

function parseSignatureCandidates(raw, fallbackTs) {{
  if (!raw) return [];
  if (raw.includes("t=") && raw.includes("v1=")) {{
    let ts = "";
    const v1List = [];
    for (const seg of raw.split(",")) {{
      const eq = seg.indexOf("=");
      if (eq <= 0) continue;
      const k = seg.slice(0, eq).trim();
      const v = seg.slice(eq + 1).trim();
      if (k === "t" && !ts) {{
        ts = v;
      }} else if (k === "v1" && v) {{
        const low = v.toLowerCase();
        if (HEX64.test(low)) v1List.push(low);
      }}
    }}
    if (ts && STRICT_INT_TS.test(ts) && v1List.length > 0) {{
      return [{{ ts, v1List }}];
    }}
    return [];
  }}
  const sig = raw.replace(/^sha256=/i, "").trim().toLowerCase();
  const fts = (fallbackTs ?? "").trim();
  if (fts && STRICT_INT_TS.test(fts) && HEX64.test(sig)) {{
    return [{{ ts: fts, v1List: [sig] }}];
  }}
  return [];
}}

function collectCandidates(hdrs) {{
  const fallbackTs = hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"] || "";
  const out = [];
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{
      out.push(...parseSignatureCandidates(hdrs[name], fallbackTs));
    }}
  }}
  return out;
}}

function bytesFromBody(rawBody) {{
  return typeof rawBody === "string" ? new TextEncoder().encode(rawBody) : rawBody;
}}

function assertNonNegativeTolerance(toleranceSec) {{
  const tol = toleranceSec === undefined ? 300 : toleranceSec;
  if (typeof tol !== "number" || !Number.isFinite(tol) || tol < 0) {{
    throw new RangeError("toleranceSec must be a finite number >= 0");
  }}
  return tol;
}}

export function verifyHookSignature(opts) {{
  const tol = assertNonNegativeTolerance(opts?.toleranceSec);
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  const candidates = collectCandidates(hdrs);
  if (candidates.length === 0) return false;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  const body = bytesFromBody(opts.rawBody);
  let matched = false;
  for (const cand of candidates) {{
    const tsNum = Number(cand.ts);
    if (!Number.isSafeInteger(tsNum) || Math.abs(now - tsNum) > tol) continue;
    const mac = createHmac("sha256", opts.secret);
    mac.update(cand.ts + ".");
    mac.update(body);
    const expected = Buffer.from(mac.digest("hex"), "utf8");
    for (const v1 of cand.v1List) {{
      const actual = Buffer.from(v1, "utf8");
      if (expected.length === actual.length && timingSafeEqual(expected, actual)) {{
        matched = true;
      }}
    }}
  }}
  return matched;
}}

export async function verifyHookSignatureAsync(opts) {{
  const tol = assertNonNegativeTolerance(opts?.toleranceSec);
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  const candidates = collectCandidates(hdrs);
  if (candidates.length === 0) return false;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  const enc = new TextEncoder();
  const body = bytesFromBody(opts.rawBody);
  const key = await crypto.subtle.importKey("raw", enc.encode(opts.secret), {{ name: "HMAC", hash: "SHA-256" }}, false, ["sign"]);
  let matched = false;
  for (const cand of candidates) {{
    const tsNum = Number(cand.ts);
    if (!Number.isSafeInteger(tsNum) || Math.abs(now - tsNum) > tol) continue;
    const prefix = enc.encode(cand.ts + ".");
    const msg = new Uint8Array(prefix.length + body.length);
    msg.set(prefix, 0);
    msg.set(body, prefix.length);
    const sigBuf = await crypto.subtle.sign("HMAC", key, msg);
    const hex = Array.from(new Uint8Array(sigBuf)).map((b) => b.toString(16).padStart(2, "0")).join("");
    for (const v1 of cand.v1List) {{
      if (hex.length !== v1.length) continue;
      let diff = 0;
      for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ v1.charCodeAt(i);
      if (diff === 0) matched = true;
    }}
  }}
  return matched;
}}

function encodePathSegment(value, name = "parameter") {{
  const s = String(value ?? "");
  if (!s || s === "." || s === ".." || s.includes("/") || s.includes("\\\\") || s.includes("?") || s.includes("#") || CTRL_RE.test(s)) {{
    throw new TypeError(`invalid path segment for ${{name}}`);
  }}
  return encodeURIComponent(s);
}}

function isBinaryContentType(ct) {{
  const low = ct.split(";", 1)[0].trim().toLowerCase();
  return BINARY_CT_PREFIXES.some((p) => low === p || (p.endsWith("/") && low.startsWith(p)));
}}

async function readBytesBounded(res, maxBytes) {{
  const clHeader = res.headers.get("content-length");
  if (clHeader) {{
    const cl = Number(clHeader);
    if (Number.isFinite(cl) && cl > maxBytes) {{
      throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
    }}
  }}
  if (res.body && typeof res.body.getReader === "function") {{
    const reader = res.body.getReader();
    const chunks = [];
    let total = 0;
    try {{
      while (true) {{
        const {{ done, value }} = await reader.read();
        if (done) break;
        if (value) {{
          total += value.byteLength;
          if (total > maxBytes) {{
            await reader.cancel().catch(() => {{}});
            throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
          }}
          chunks.push(value);
        }}
      }}
    }} finally {{
      reader.releaseLock?.();
    }}
    const out = new Uint8Array(total);
    let offset = 0;
    for (const c of chunks) {{
      out.set(c, offset);
      offset += c.byteLength;
    }}
    return out;
  }}
  const buf = new Uint8Array(await res.arrayBuffer());
  if (buf.byteLength > maxBytes) {{
    throw new Error(`response exceeds maxResponseBytes (${{maxBytes}})`);
  }}
  return buf;
}}

export class {title}Client {{
  constructor(opts = {{}}) {{
    const apiKey = opts.apiKey ?? "";
    if (/[\\r\\n\\x00]/.test(apiKey)) {{
      throw new TypeError("apiKey must not contain CR, LF, or NUL characters");
    }}
    this.apiKey = apiKey;
    const rawBase = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\\/+$/, "");
    const parsedBase = new URL(rawBase);
    if (parsedBase.protocol !== "https:" && parsedBase.protocol !== "http:") {{
      throw new TypeError("baseUrl must use http:// or https://");
    }}
    if (parsedBase.username || parsedBase.password || parsedBase.search || parsedBase.hash) {{
      throw new TypeError("baseUrl must not include userinfo, query, or fragment");
    }}
    this.baseUrl = rawBase;
    this.baseOrigin = parsedBase.origin;
    this.timeoutMs = opts.timeoutMs ?? 30000;
    const maxBytes = opts.maxResponseBytes ?? DEFAULT_MAX_RESPONSE_BYTES;
    if (!Number.isFinite(maxBytes) || maxBytes <= 0) {{
      throw new RangeError("maxResponseBytes must be > 0");
    }}
    this.maxResponseBytes = Math.floor(maxBytes);
    this.fetchImpl = opts.fetchImpl ?? globalThis.fetch;
  }}

  async request(method, path, options = {{}}) {{
    if (typeof path !== "string" || !path.startsWith("/") || path.startsWith("//") || path.includes("\\\\") || CTRL_RE.test(path)) {{
      throw new TypeError("path must be a relative path starting with a single '/'");
    }}
    const url = new URL(this.baseUrl + path);
    if (url.origin !== this.baseOrigin || url.username || url.password) {{
      throw new TypeError("resolved URL origin does not match baseUrl");
    }}
    if (options.query) {{
      for (const [k, v] of Object.entries(options.query)) {{
        if (v !== undefined) url.searchParams.set(k, String(v));
      }}
    }}
    const headers = Object.create(null);
    if (options.headers) {{
      for (const [k, v] of Object.entries(options.headers)) {{
        if (typeof v === "string") headers[k] = v;
      }}
    }}
    const hasAuth = Object.keys(headers).some((k) => k.toLowerCase() === "authorization");
    if (this.apiKey && !hasAuth) {{
      headers["Authorization"] = `Bearer ${{this.apiKey}}`;
    }}
    let body;
    if (options.body !== undefined) {{
      if (typeof options.body === "string" || options.body instanceof Uint8Array) {{
        body = options.body;
      }} else {{
        const hasCT = Object.keys(headers).some((k) => k.toLowerCase() === "content-type");
        if (!hasCT) headers["Content-Type"] = "application/json";
        body = JSON.stringify(options.body);
      }}
    }}
    const res = await this.fetchImpl(url.toString(), {{
      method,
      headers,
      body,
      redirect: "error",
      signal: AbortSignal.timeout(this.timeoutMs),
    }});
    if (res.status >= 300 && res.status < 400) {{
      throw new IsomericaAPIError(res.status, `HTTP ${{res.status}} redirect rejected`, null);
    }}
    const ct = res.headers.get("content-type") ?? "";
    const rawBytes = await readBytesBounded(res, this.maxResponseBytes);
    if (!res.ok) {{
      const text = new TextDecoder("utf-8").decode(rawBytes);
      let parsed = text;
      if (ct.toLowerCase().includes("application/json")) {{
        try {{ parsed = JSON.parse(text); }} catch {{ parsed = text; }}
      }}
      const msg = (parsed && typeof parsed === "object" && "error" in parsed && String(parsed.error)) || `HTTP ${{res.status}}`;
      throw new IsomericaAPIError(res.status, msg, parsed);
    }}
    if (options.raw || isBinaryContentType(ct)) {{
      return rawBytes;
    }}
    const text = new TextDecoder("utf-8").decode(rawBytes);
    if (ct.toLowerCase().includes("application/json")) {{
      try {{ return JSON.parse(text); }} catch {{ return null; }}
    }}
    return text;
  }}

{chr(10).join(mjs_methods)}
}}
"""
    (pkg_dir / "dist" / "index.mjs").write_text(mjs_src, encoding="utf-8")

    dts_src = f"""export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions {{ apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }}
export interface RequestOptions {{ query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }}
export interface VerifyOptions {{ rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }}
export class IsomericaAPIError extends Error {{ readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }}
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class {title}Client {{
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
{chr(10).join(dts_methods)}
}}
"""
    (pkg_dir / "dist" / "index.d.ts").write_text(dts_src, encoding="utf-8")

    readme = f"""# `@isomerica/{slug}`

Zero-dependency TypeScript / ESM SDK for [{slug}.dev](https://{slug}.dev) — {desc}.

```js
import {{ {title}Client, verifyHookSignature }} from "@isomerica/{slug}";

const client = new {title}Client({{ apiKey: process.env.{slug.upper()}_API_KEY }});
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `{base_url}/openapi.json`
- Postman v2.1: `https://{slug}.dev/postman.json`
- Bruno v1: `https://{slug}.dev/bruno.json`
"""
    (pkg_dir / "README.md").write_text(readme, encoding="utf-8")


def write_python_package(slug: str, title: str, sig_hdr: str, desc: str, base_url: str, version: str, ops: list[dict], out_root: Path = ROOT) -> None:
    pkg_dir = out_root / "python" / "packages" / f"isomerica-{slug}"
    mod_name = f"isomerica_{slug}"
    mod_dir = pkg_dir / "src" / mod_name
    mod_dir.mkdir(parents=True, exist_ok=True)
    ver = version if re.match(r"^\d+\.\d+\.\d+", version) else "0.1.0"

    pyproject = f"""[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "isomerica-{slug}"
version = "{ver}"
description = "{desc}"
readme = "README.md"
license = {{ text = "MIT" }}
requires-python = ">=3.9"
dependencies = []

[project.urls]
Homepage = "https://{slug}.dev"
Repository = "https://github.com/dnoe/isomerica-sdks"
OpenAPI = "{base_url}/openapi.json"
"""
    (pkg_dir / "pyproject.toml").write_text(pyproject, encoding="utf-8")
    (mod_dir / "py.typed").write_text("", encoding="utf-8")

    sig_aliases = [sig_hdr.lower(), "x-hook-signature", "x-webhook-signature"]
    webhook_py = f'''"""HMAC-SHA256 webhook signature verification for {slug}.dev."""

from __future__ import annotations

import hmac
import hashlib
import re
import time
from typing import List, Mapping, Optional, Tuple, Union

SIGNATURE_HEADERS = {tuple(sig_aliases)!r}
_HEX64 = re.compile(r"^[0-9a-f]{{64}}$")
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
    norm = {{k.lower(): v.strip() for k, v in (headers or {{}}).items() if isinstance(v, str)}}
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
'''
    (mod_dir / "webhook.py").write_text(webhook_py, encoding="utf-8")

    py_methods = []
    for op in ops:
        m = op["py_name"]
        doc = op["summary"].replace('"""', "'''")
        p_args = [f"{to_snake(p)}: str" for p in op["path_params"]]
        sig_str = ", ".join(["self"] + p_args + ["query: Optional[Dict[str, Any]] = None", "body: Any = None", "headers: Optional[Dict[str, str]] = None", "raw: bool = False"])
        path_expr = op["path"]
        for p in op["path_params"]:
            sn = to_snake(p)
            path_expr = path_expr.replace("{" + p + "}", f'{{_encode_path_segment({sn}, {p!r})}}')
        py_methods.append(f'''    def {m}({sig_str}) -> Any:
        """{doc}"""
        return self.request("{op['method']}", f"{path_expr}", query=query, body=body, headers=headers, raw=raw)''')

    client_py = f'''"""Auto-generated zero-dependency Python client for {slug}.dev (MIT License)."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = {base_url!r}
DEFAULT_MAX_RESPONSE_BYTES = 50 * 1024 * 1024
_CTRL_RE = re.compile(r"[\\x00-\\x1f\\x7f]")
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
        or "\\\\" in s
        or "?" in s
        or "#" in s
        or _CTRL_RE.search(s)
    ):
        raise ValueError(f"invalid path segment for {{name}}")
    return urllib.parse.quote(s, safe="")


def _is_binary_content_type(ct: str) -> bool:
    low = ct.split(";", 1)[0].strip().lower()
    return any(low == p or (p.endswith("/") and low.startswith(p)) for p in _BINARY_CT_PREFIXES)


def _read_bounded(stream: Any, max_bytes: int) -> bytes:
    data = stream.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise ValueError(f"response exceeds max_response_bytes ({{max_bytes}})")
    return data


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class {title}Client:
    def __init__(
        self,
        api_key: str = "",
        base_url: str = DEFAULT_BASE_URL,
        timeout_sec: float = 30.0,
        max_response_bytes: int = DEFAULT_MAX_RESPONSE_BYTES,
    ) -> None:
        if any(ch in api_key for ch in ("\\r", "\\n", "\\x00")):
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
        if not isinstance(path, str) or not path.startswith("/") or path.startswith("//") or "\\\\" in path or _CTRL_RE.search(path):
            raise ValueError("path must be a relative path starting with a single '/'")
        url = self.base_url + path
        parsed = urllib.parse.urlsplit(url)
        if (parsed.scheme.lower(), parsed.netloc.lower()) != self._base_origin or parsed.username or parsed.password:
            raise ValueError("resolved URL origin does not match base_url")
        if query:
            clean = {{k: v for k, v in query.items() if v is not None}}
            if clean:
                url = url + "?" + urllib.parse.urlencode(clean)
        hdrs = dict(headers or {{}})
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
            req.add_unredirected_header("Authorization", f"Bearer {{self.api_key}}")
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
            msg = parsed_err.get("error", f"HTTP {{exc.code}}") if isinstance(parsed_err, dict) else f"HTTP {{exc.code}}"
            raise IsomericaAPIError(exc.code, str(msg), parsed_err) from exc

{chr(10).join(py_methods)}
'''
    (mod_dir / "client.py").write_text(client_py, encoding="utf-8")

    init_py = f'''from .client import DEFAULT_BASE_URL, DEFAULT_MAX_RESPONSE_BYTES, IsomericaAPIError, {title}Client
from .webhook import SIGNATURE_HEADERS, verify_hook_signature

__all__ = ["DEFAULT_BASE_URL", "DEFAULT_MAX_RESPONSE_BYTES", "SIGNATURE_HEADERS", "IsomericaAPIError", "{title}Client", "verify_hook_signature"]
'''
    (mod_dir / "__init__.py").write_text(init_py, encoding="utf-8")

    readme = f"""# `isomerica-{slug}`

Zero-dependency typed Python SDK (Python 3.9+) for [{slug}.dev](https://{slug}.dev) — {desc}.

```python
from isomerica_{slug} import {title}Client, verify_hook_signature

client = {title}Client(api_key="YOUR_API_KEY")
```
"""
    (pkg_dir / "README.md").write_text(readme, encoding="utf-8")


def write_make_blueprint(slug: str, title: str, base_url: str, ops: list[dict], out_root: Path = ROOT) -> None:
    make_dir = out_root / "connectors" / "make"
    make_dir.mkdir(parents=True, exist_ok=True)
    if slug in PRIMARY_MAKE_ENDPOINTS:
        primary_method, primary_path = PRIMARY_MAKE_ENDPOINTS[slug]
    else:
        primary = next(
            (o for o in ops if o["method"] == "POST" and is_connector_safe_path(o["path"])),
            ops[0],
        )
        primary_method, primary_path = primary["method"], primary["path"]
    bp = {
        "name": f"{title} ({slug}.dev) — Webhook Intake & API Blueprint",
        "flow": [
            {
                "id": 1,
                "module": "gateway:CustomWebHook",
                "version": 1,
                "parameters": {"hook": f"{{{{replace_with_{slug}_webhook_id}}}}"},
                "mapper": {},
                "metadata": {"designer": {"x": 0, "y": 0}},
            },
            {
                "id": 2,
                "module": "http:ActionSendData",
                "version": 3,
                "parameters": {"handleErrors": True, "useNewZLibDeCompress": True},
                "mapper": {
                    "url": f"{base_url}{primary_path}",
                    "method": primary_method.lower(),
                    "headers": [
                        {"name": "Authorization", "value": f"Bearer {{{{{slug.upper()}_API_KEY}}}}"},
                        {"name": "Content-Type", "value": "application/json"},
                    ],
                    "bodyType": "raw",
                    "data": "{{1}}",
                    "parseResponse": True,
                },
                "metadata": {"designer": {"x": 300, "y": 0}},
            },
        ],
        "metadata": {
            "instant": True,
            "version": 1,
            "scenario": {"roundtrips": 1, "maxErrors": 3, "autoCommit": True, "sequential": False},
            "designer": {"orphans": []},
            "zone": "us1.make.com",
            "service": f"https://{slug}.dev",
            "openapi": f"{base_url}/openapi.json",
        },
    }
    (make_dir / f"{slug}-blueprint.json").write_text(json.dumps(bp, indent=2) + "\n", encoding="utf-8")


def write_pipeline_make_blueprint(out_root: Path = ROOT) -> None:
    make_dir = out_root / "connectors" / "make"
    make_dir.mkdir(parents=True, exist_ok=True)
    stages = [
        (1, "SieveHook Verify & Dedup", "https://api.sievehook.dev/v1/in/{{SIEVEHOOK_ROUTE_ID}}"),
        (2, "MapHook Declarative Transform", "https://api.maphook.dev/v1/in/{{MAPHOOK_ROUTE_ID}}"),
        (3, "JoinHook Multi-Event Barrier", "https://api.joinhook.dev/v1/in/{{JOINHOOK_BARRIER_ID}}"),
        (4, "SpoolHook Durable Delivery", "https://api.spoolhook.dev/v1/in/{{SPOOLHOOK_QUEUE_ID}}"),
    ]
    flow = []
    for idx, label, url in stages:
        flow.append({
            "id": idx,
            "module": "http:ActionSendData",
            "version": 3,
            "parameters": {"handleErrors": True},
            "mapper": {
                "url": url,
                "method": "post",
                "headers": [
                    {"name": "Authorization", "value": "Bearer {{ISOMERICA_PIPELINE_KEY}}"},
                    {"name": "Content-Type", "value": "application/json"},
                ],
                "bodyType": "raw",
                "data": "{}" if idx == 1 else f"{{{{{idx - 1}.data}}}}",
                "parseResponse": True,
            },
            "metadata": {"designer": {"x": (idx - 1) * 300, "y": 0}, "restore": {"expect": {"label": label}}},
        })
    bp = {
        "name": "Isomerica 4-Stage Webhook Pipeline (SieveHook -> MapHook -> JoinHook -> SpoolHook)",
        "flow": flow,
        "metadata": {
            "instant": True,
            "version": 1,
            "scenario": {"roundtrips": 1, "maxErrors": 3, "autoCommit": True, "sequential": True},
            "designer": {"orphans": []},
            "zone": "us1.make.com",
        },
    }
    (make_dir / "00-webhook-pipeline-blueprint.json").write_text(json.dumps(bp, indent=2) + "\n", encoding="utf-8")


def write_zapier_app(slug: str, title: str, base_url: str, version: str, ops: list[dict], out_root: Path = ROOT) -> None:
    zdir = out_root / "connectors" / "zapier" / slug
    creates_dir = zdir / "creates"
    (zdir / "triggers").mkdir(parents=True, exist_ok=True)
    creates_dir.mkdir(parents=True, exist_ok=True)
    # Remove stale create files so excluded endpoints never linger after regeneration.
    for old_file in creates_dir.glob("*.js"):
        old_file.unlink()

    ver = version if re.match(r"^\d+\.\d+\.\d+", version) else "0.1.0"
    pkg = {
        "name": f"zapier-{slug}",
        "version": ver,
        "description": f"Zapier Platform CLI connector for {slug}.dev",
        "main": "index.js",
        "license": "MIT",
        "dependencies": {"zapier-platform-core": "^15.0.0"},
    }
    (zdir / "package.json").write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")

    if slug in SUITE_AUTH_SERVICES:
        test_url = f"{base_url}/v1/suite/status"
        conn_label = f"{title} ({{{{bundle.inputData.tenant_id}}}})"
    elif slug == "zughook":
        test_url = f"{base_url}/v1/tenant/me"
        conn_label = f"{title} ({{{{bundle.inputData.tenant.id}}}})"
    else:
        test_url = f"{base_url}/v1/usage"
        conn_label = f"{title} ({{{{bundle.inputData.plan}}}})"

    auth_js = f"""module.exports = {{
  type: "custom",
  fields: [
    {{
      key: "apiKey",
      label: "{title} API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://{slug}.dev/app",
    }},
  ],
  test: {{
    url: "{test_url}",
    headers: {{ Authorization: "Bearer {{{{bundle.authData.apiKey}}}}" }},
  }},
  connectionLabel: "{conn_label}",
}};
"""
    (zdir / "authentication.js").write_text(auth_js, encoding="utf-8")

    trig_js = f"""module.exports = {{
  key: "{slug}_webhook",
  noun: "Event",
  display: {{
    label: "New {title} Webhook Event",
    description: "Triggers when {slug}.dev posts a signed webhook event to Zapier.",
  }},
  operation: {{
    type: "hook",
    performSubscribe: async (z, bundle) => ({{ id: bundle.targetUrl }}),
    performUnsubscribe: async () => ({{}}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: {{ event: "{slug}.event", service: "{slug}", received_at: "2026-12-25T00:00:00Z" }},
  }},
}};
"""
    (zdir / "triggers" / "webhook.js").write_text(trig_js, encoding="utf-8")

    safe_posts = [o for o in ops if o["method"] == "POST" and is_connector_safe_path(o["path"])]
    by_path = {o["path"]: o for o in safe_posts}
    create_ops: list[dict] = []
    seen_paths: set[str] = set()
    for preferred in ZAPIER_CREATE_PREFS.get(slug, []):
        if preferred in by_path and preferred not in seen_paths:
            create_ops.append(by_path[preferred])
            seen_paths.add(preferred)
    for o in safe_posts:
        if len(create_ops) >= 5:
            break
        if o["path"] not in seen_paths:
            create_ops.append(o)
            seen_paths.add(o["path"])
    if not create_ops:
        create_ops = [{"py_name": "invoke_api", "summary": f"Call {title} API", "method": "GET", "path": "/healthz"}]
    trailing_stop = {"a", "an", "the", "and", "or", "for", "from", "to", "of", "in", "on", "with", "via", "into", "by", "as", "at"}

    def _zapier_label(text: str, limit: int = 50) -> str:
        clean = " ".join((text or "").replace("\n", " ").split()).strip(" -:,;.")
        if len(clean) <= limit:
            words = clean.split()
        else:
            cut = clean[:limit].rsplit(" ", 1)[0]
            words = (cut or clean[:limit]).split()
        while len(words) > 2 and words[-1].lower().strip(" -:,;.") in trailing_stop:
            words.pop()
        out = " ".join(words).strip(" -:,;.")
        return out or clean[:limit].strip()

    def _zapier_noun(path: str, fallback: str) -> str:
        p = path.lower()
        for needle, noun in [
            ("invoice", "Invoice"),
            ("datev", "DATEV Export"),
            ("render", "E-Invoice"),
            ("receipt", "Receipt"),
            ("certif", "Certification"),
            ("label", "Shipping Label"),
            ("ack", "Acknowledgment"),
            ("reconcile", "Reconciliation"),
            ("compile", "Payment File"),
            ("queue", "Queue"),
            ("route", "Route"),
            ("parse", "Document"),
            ("validate", "Validation"),
            ("verify", "Verification"),
            ("lint", "Audit"),
            ("redact", "Redaction"),
        ]:
            if needle in p:
                return noun
        return fallback

    create_requires = []
    for co in create_ops:
        ckey = co["py_name"]
        label = _zapier_label(co["summary"], 50)
        noun = _zapier_noun(co["path"], title)
        cj = f"""module.exports = {{
  key: "{ckey}",
  noun: {json.dumps(noun)},
  display: {{
    label: {json.dumps(label)},
    description: {json.dumps(co['summary'])},
  }},
  operation: {{
    inputFields: [
      {{ key: "payload_json", label: "Request Body (JSON)", type: "text", required: false }},
    ],
    perform: async (z, bundle) => {{
      const res = await z.request({{
        url: "{base_url}{co['path']}",
        method: "{co['method']}",
        headers: {{
          Authorization: `Bearer ${{bundle.authData.apiKey}}`,
          "Content-Type": "application/json",
        }},
        body: bundle.inputData.payload_json ? JSON.parse(bundle.inputData.payload_json) : undefined,
      }});
      return res.data;
    }},
    sample: {{ ok: true }},
  }},
}};
"""
        (creates_dir / f"{ckey}.js").write_text(cj, encoding="utf-8")
        create_requires.append((ckey, f"./creates/{ckey}"))

    creates_block = ",\n    ".join(f'"{k}": require("{p}")' for k, p in create_requires)
    index_js = f"""const authentication = require("./authentication");
const webhookTrigger = require("./triggers/webhook");

module.exports = {{
  version: require("./package.json").version,
  platformVersion: require("zapier-platform-core").version,
  authentication,
  triggers: {{
    [webhookTrigger.key]: webhookTrigger,
  }},
  creates: {{
    {creates_block},
  }},
}};
"""
    (zdir / "index.js").write_text(index_js, encoding="utf-8")
    (zdir / "README.md").write_text(
        f"# Zapier Platform CLI — `{title}` (`{slug}.dev`)\n\n"
        f"Run `zapier validate && zapier push` inside this directory with your Zapier CLI account.\n",
        encoding="utf-8",
    )


def _collect_generated_files(base: Path) -> set[str]:
    rels: set[str] = set()
    for top in ("specs", "python", "typescript", "connectors"):
        tdir = base / top
        if not tdir.exists():
            continue
        for p in tdir.rglob("*"):
            if p.is_file() and "__pycache__" not in p.parts:
                rels.add(p.relative_to(base).as_posix())
    return rels


def generate_all(out_root: Path, use_cached: bool, specs_source: Path) -> tuple[int, int]:
    specs_dir = out_root / "specs"
    specs_dir.mkdir(parents=True, exist_ok=True)
    total_ops = 0

    for slug, title, sig_hdr, desc in SERVICES:
        src_spec_path = specs_source / f"{slug}.openapi.json"
        dst_spec_path = specs_dir / f"{slug}.openapi.json"
        if use_cached and src_spec_path.exists():
            spec = normalize_spec_servers(slug, json.loads(src_spec_path.read_text(encoding="utf-8")))
        else:
            spec = fetch_spec(slug)
        dst_spec_path.write_text(json.dumps(spec, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        version = str((spec.get("info") or {}).get("version") or "0.1.0")
        base_url = server_url(spec, slug)
        ops = extract_ops(spec)
        total_ops += len(ops)
        write_ts_package(slug, title, sig_hdr, desc, base_url, version, ops, out_root=out_root)
        write_python_package(slug, title, sig_hdr, desc, base_url, version, ops, out_root=out_root)
        write_make_blueprint(slug, title, base_url, ops, out_root=out_root)
        write_zapier_app(slug, title, base_url, version, ops, out_root=out_root)
        if out_root == ROOT:
            print(f"generated {slug}: {len(ops)} ops ({base_url})")

    write_pipeline_make_blueprint(out_root=out_root)
    return len(SERVICES), total_ops


def main() -> int:
    use_cached = "--offline" in sys.argv
    check_only = "--check" in sys.argv
    if check_only:
        with tempfile.TemporaryDirectory(prefix="isomerica-sdks-check-") as td:
            tmp_root = Path(td)
            n_svcs, total_ops = generate_all(tmp_root, use_cached=use_cached, specs_source=ROOT / "specs")
            expected = _collect_generated_files(tmp_root)
            actual = _collect_generated_files(ROOT)
            missing = sorted(expected - actual)
            extra = sorted(actual - expected)
            changed = sorted(
                rel
                for rel in (expected & actual)
                if (tmp_root / rel).read_bytes() != (ROOT / rel).read_bytes()
            )
            if missing or extra or changed:
                print("DRIFT DETECTED in generated SDK/connector artifacts:", file=sys.stderr)
                for r in missing:
                    print(f"  MISSING: {r}", file=sys.stderr)
                for r in extra:
                    print(f"  EXTRA:   {r}", file=sys.stderr)
                for r in changed:
                    print(f"  CHANGED: {r}", file=sys.stderr)
                return 1
            print(f"CHECK OK: {n_svcs} services, {total_ops} ops match committed artifacts byte-for-byte")
            return 0

    n_svcs, total_ops = generate_all(ROOT, use_cached=use_cached, specs_source=ROOT / "specs")
    print(f"DONE: {n_svcs} services, {total_ops} total operations, {n_svcs + 1} Make blueprints, {n_svcs} Zapier apps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
