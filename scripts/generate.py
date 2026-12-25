#!/usr/bin/env python3
"""Generate typed zero-dep TypeScript & Python SDKs, Make.com blueprints, and Zapier
Platform CLI definitions for all 15 isomerica *hook.dev services from /openapi.json.
"""

from __future__ import annotations

import json
import os
import re
import sys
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
]

HTTP_METHODS = ("get", "post", "put", "patch", "delete")


def fetch_spec(slug: str) -> dict:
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
                        return data
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"failed fetching OpenAPI for {slug}: {last_err}")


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


def extract_ops(spec: dict) -> list[dict]:
    paths = spec.get("paths") or {}
    ops = []
    seen_names: set[str] = set()
    for path in sorted(paths.keys()):
        if not (path.startswith("/v1/") or path == "/healthz"):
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
    servers = spec.get("servers") or []
    if servers and isinstance(servers[0], dict) and servers[0].get("url"):
        return str(servers[0]["url"]).rstrip("/")
    return f"https://api.{slug}.dev"


def write_ts_package(slug: str, title: str, sig_hdr: str, desc: str, base_url: str, version: str, ops: list[dict]) -> None:
    pkg_dir = ROOT / "typescript" / "packages" / slug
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
            path_tpl = path_tpl.replace("{" + p + "}", "${encodeURIComponent(String(pathParams." + to_camel(to_snake(p)) + "))}")
        has_path = len(op["path_params"]) > 0
        pp_type = ""
        if has_path:
            fields = "; ".join(f"{to_camel(to_snake(p))}: string" for p in op["path_params"])
            pp_type = f"pathParams: {{ {fields} }}, "
        sig_args_ts = f"{pp_type}options?: RequestOptions"
        sig_args_mjs = "pathParams, options" if has_path else "options"
        if has_path:
            call_opts = "options"
            path_expr = f"`{path_tpl}`"
        else:
            call_opts = "options"
            path_expr = f"'{op['path']}'"
        ts_methods.append(f"""  /** {doc} */
  async {m}({sig_args_ts}): Promise<any> {{
    return this.request("{op['method']}", {path_expr}, {call_opts});
  }}""")
        mjs_methods.append(f"""  /** {doc} */
  async {m}({sig_args_mjs}) {{
    return this.request("{op['method']}", {path_expr}, {call_opts});
  }}""")
        dts_methods.append(f"  /** {doc} */\n  {m}({sig_args_ts}): Promise<any>;")

    sig_header_aliases = json.dumps([sig_hdr.lower(), "x-hook-signature", "x-webhook-signature"])

    ts_src = f"""// Auto-generated by scripts/generate.py for {slug}.dev (MIT License)
import {{ createHmac, timingSafeEqual }} from "node:crypto";

export const DEFAULT_BASE_URL = {json.dumps(base_url)};
export const SIGNATURE_HEADERS = {sig_header_aliases} as const;

export interface ClientOptions {{
  apiKey?: string;
  baseUrl?: string;
  timeoutMs?: number;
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
  const out: Record<string, string> = {{}};
  for (const [k, v] of Object.entries(h || {{}})) {{
    if (typeof v === "string") out[k.toLowerCase()] = v.trim();
  }}
  return out;
}}

function parseSignatureHeader(raw: string, fallbackTs?: string): {{ ts: string; v1: string }} | null {{
  if (!raw) return null;
  if (raw.includes("t=") && raw.includes("v1=")) {{
    const parts: Record<string, string> = {{}};
    for (const seg of raw.split(",")) {{
      const [k, v] = seg.split("=", 2);
      if (k && v) parts[k.trim()] = v.trim();
    }}
    if (parts.t && parts.v1) return {{ ts: parts.t, v1: parts.v1.toLowerCase() }};
  }}
  const sig = raw.replace(/^sha256=/i, "").trim().toLowerCase();
  if (fallbackTs && /^[0-9a-f]{{64}}$/.test(sig)) {{
    return {{ ts: fallbackTs, v1: sig }};
  }}
  return null;
}}

function bytesFromBody(rawBody: string | Uint8Array): Uint8Array {{
  return typeof rawBody === "string" ? new TextEncoder().encode(rawBody) : rawBody;
}}

export function verifyHookSignature(opts: VerifyOptions): boolean {{
  if (!opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  let rawSig = "";
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{ rawSig = hdrs[name]; break; }}
  }}
  const parsed = parseSignatureHeader(rawSig, hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"]);
  if (!parsed) return false;
  const tsNum = Number(parsed.ts);
  if (!Number.isFinite(tsNum)) return false;
  const tol = opts.toleranceSec ?? 300;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  if (tol > 0 && Math.abs(now - tsNum) > tol) return false;
  const body = bytesFromBody(opts.rawBody);
  const mac = createHmac("sha256", opts.secret);
  mac.update(parsed.ts + ".");
  mac.update(body);
  const expected = Buffer.from(mac.digest("hex"), "utf8");
  const actual = Buffer.from(parsed.v1, "utf8");
  if (expected.length !== actual.length) return false;
  return timingSafeEqual(expected, actual);
}}

export async function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean> {{
  if (!opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  let rawSig = "";
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{ rawSig = hdrs[name]; break; }}
  }}
  const parsed = parseSignatureHeader(rawSig, hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"]);
  if (!parsed) return false;
  const tsNum = Number(parsed.ts);
  if (!Number.isFinite(tsNum)) return false;
  const tol = opts.toleranceSec ?? 300;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  if (tol > 0 && Math.abs(now - tsNum) > tol) return false;
  const enc = new TextEncoder();
  const body = bytesFromBody(opts.rawBody);
  const prefix = enc.encode(parsed.ts + ".");
  const msg = new Uint8Array(prefix.length + body.length);
  msg.set(prefix, 0);
  msg.set(body, prefix.length);
  const key = await crypto.subtle.importKey("raw", enc.encode(opts.secret), {{ name: "HMAC", hash: "SHA-256" }}, false, ["sign"]);
  const sigBuf = await crypto.subtle.sign("HMAC", key, msg);
  const hex = Array.from(new Uint8Array(sigBuf)).map((b) => b.toString(16).padStart(2, "0")).join("");
  if (hex.length !== parsed.v1.length) return false;
  let diff = 0;
  for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ parsed.v1.charCodeAt(i);
  return diff === 0;
}}

export class {title}Client {{
  private readonly apiKey: string;
  private readonly baseUrl: string;
  private readonly timeoutMs: number;
  private readonly fetchImpl: typeof fetch;

  constructor(opts: ClientOptions = {{}}) {{
    this.apiKey = opts.apiKey ?? "";
    this.baseUrl = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\\/+$/, "");
    this.timeoutMs = opts.timeoutMs ?? 30000;
    this.fetchImpl = opts.fetchImpl ?? globalThis.fetch;
  }}

  async request(method: string, path: string, options: RequestOptions = {{}}): Promise<any> {{
    const url = new URL(this.baseUrl + path);
    if (options.query) {{
      for (const [k, v] of Object.entries(options.query)) {{
        if (v !== undefined) url.searchParams.set(k, String(v));
      }}
    }}
    const headers: Record<string, string> = {{ ...(options.headers ?? {{}}) }};
    if (this.apiKey && !headers["Authorization"]) {{
      headers["Authorization"] = `Bearer ${{this.apiKey}}`;
    }}
    let body: BodyInit | undefined;
    if (options.body !== undefined) {{
      if (typeof options.body === "string" || options.body instanceof Uint8Array) {{
        body = options.body;
      }} else {{
        headers["Content-Type"] = headers["Content-Type"] ?? "application/json";
        body = JSON.stringify(options.body);
      }}
    }}
    const res = await this.fetchImpl(url.toString(), {{
      method,
      headers,
      body,
      signal: AbortSignal.timeout(this.timeoutMs),
    }});
    const ct = res.headers.get("content-type") ?? "";
    const data = options.raw
      ? await res.text()
      : ct.includes("application/json")
        ? await res.json().catch(() => null)
        : await res.text();
    if (!res.ok) {{
      const msg = (data && typeof data === "object" && "error" in data && String((data as any).error)) || `HTTP ${{res.status}}`;
      throw new IsomericaAPIError(res.status, msg, data);
    }}
    return data;
  }}

{chr(10).join(ts_methods)}
}}
"""
    (pkg_dir / "src" / "index.ts").write_text(ts_src, encoding="utf-8")

    mjs_src = f"""// Auto-generated by scripts/generate.py for {slug}.dev (MIT License)
import {{ createHmac, timingSafeEqual }} from "node:crypto";

export const DEFAULT_BASE_URL = {json.dumps(base_url)};
export const SIGNATURE_HEADERS = {sig_header_aliases};

export class IsomericaAPIError extends Error {{
  constructor(status, message, body) {{
    super(message);
    this.name = "IsomericaAPIError";
    this.status = status;
    this.body = body;
  }}
}}

function normalizeHeaders(h) {{
  const out = {{}};
  for (const [k, v] of Object.entries(h || {{}})) {{
    if (typeof v === "string") out[k.toLowerCase()] = v.trim();
  }}
  return out;
}}

function parseSignatureHeader(raw, fallbackTs) {{
  if (!raw) return null;
  if (raw.includes("t=") && raw.includes("v1=")) {{
    const parts = {{}};
    for (const seg of raw.split(",")) {{
      const [k, v] = seg.split("=", 2);
      if (k && v) parts[k.trim()] = v.trim();
    }}
    if (parts.t && parts.v1) return {{ ts: parts.t, v1: parts.v1.toLowerCase() }};
  }}
  const sig = raw.replace(/^sha256=/i, "").trim().toLowerCase();
  if (fallbackTs && /^[0-9a-f]{{64}}$/.test(sig)) return {{ ts: fallbackTs, v1: sig }};
  return null;
}}

function bytesFromBody(rawBody) {{
  return typeof rawBody === "string" ? new TextEncoder().encode(rawBody) : rawBody;
}}

export function verifyHookSignature(opts) {{
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  let rawSig = "";
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{ rawSig = hdrs[name]; break; }}
  }}
  const parsed = parseSignatureHeader(rawSig, hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"]);
  if (!parsed) return false;
  const tsNum = Number(parsed.ts);
  if (!Number.isFinite(tsNum)) return false;
  const tol = opts.toleranceSec ?? 300;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  if (tol > 0 && Math.abs(now - tsNum) > tol) return false;
  const body = bytesFromBody(opts.rawBody);
  const mac = createHmac("sha256", opts.secret);
  mac.update(parsed.ts + ".");
  mac.update(body);
  const expected = Buffer.from(mac.digest("hex"), "utf8");
  const actual = Buffer.from(parsed.v1, "utf8");
  if (expected.length !== actual.length) return false;
  return timingSafeEqual(expected, actual);
}}

export async function verifyHookSignatureAsync(opts) {{
  if (!opts || !opts.secret) return false;
  const hdrs = normalizeHeaders(opts.headers);
  let rawSig = "";
  for (const name of SIGNATURE_HEADERS) {{
    if (hdrs[name]) {{ rawSig = hdrs[name]; break; }}
  }}
  const parsed = parseSignatureHeader(rawSig, hdrs["x-hook-timestamp"] || hdrs["x-webhook-timestamp"]);
  if (!parsed) return false;
  const tsNum = Number(parsed.ts);
  if (!Number.isFinite(tsNum)) return false;
  const tol = opts.toleranceSec ?? 300;
  const now = opts.nowUnix ?? Math.floor(Date.now() / 1000);
  if (tol > 0 && Math.abs(now - tsNum) > tol) return false;
  const enc = new TextEncoder();
  const body = bytesFromBody(opts.rawBody);
  const prefix = enc.encode(parsed.ts + ".");
  const msg = new Uint8Array(prefix.length + body.length);
  msg.set(prefix, 0);
  msg.set(body, prefix.length);
  const key = await crypto.subtle.importKey("raw", enc.encode(opts.secret), {{ name: "HMAC", hash: "SHA-256" }}, false, ["sign"]);
  const sigBuf = await crypto.subtle.sign("HMAC", key, msg);
  const hex = Array.from(new Uint8Array(sigBuf)).map((b) => b.toString(16).padStart(2, "0")).join("");
  if (hex.length !== parsed.v1.length) return false;
  let diff = 0;
  for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ parsed.v1.charCodeAt(i);
  return diff === 0;
}}

export class {title}Client {{
  constructor(opts = {{}}) {{
    this.apiKey = opts.apiKey ?? "";
    this.baseUrl = (opts.baseUrl ?? DEFAULT_BASE_URL).replace(/\\/+$/, "");
    this.timeoutMs = opts.timeoutMs ?? 30000;
    this.fetchImpl = opts.fetchImpl ?? globalThis.fetch;
  }}

  async request(method, path, options = {{}}) {{
    const url = new URL(this.baseUrl + path);
    if (options.query) {{
      for (const [k, v] of Object.entries(options.query)) {{
        if (v !== undefined) url.searchParams.set(k, String(v));
      }}
    }}
    const headers = {{ ...(options.headers ?? {{}}) }};
    if (this.apiKey && !headers["Authorization"]) {{
      headers["Authorization"] = `Bearer ${{this.apiKey}}`;
    }}
    let body;
    if (options.body !== undefined) {{
      if (typeof options.body === "string" || options.body instanceof Uint8Array) {{
        body = options.body;
      }} else {{
        headers["Content-Type"] = headers["Content-Type"] ?? "application/json";
        body = JSON.stringify(options.body);
      }}
    }}
    const res = await this.fetchImpl(url.toString(), {{
      method,
      headers,
      body,
      signal: AbortSignal.timeout(this.timeoutMs),
    }});
    const ct = res.headers.get("content-type") ?? "";
    const data = options.raw
      ? await res.text()
      : ct.includes("application/json")
        ? await res.json().catch(() => null)
        : await res.text();
    if (!res.ok) {{
      const msg = (data && typeof data === "object" && "error" in data && String(data.error)) || `HTTP ${{res.status}}`;
      throw new IsomericaAPIError(res.status, msg, data);
    }}
    return data;
  }}

{chr(10).join(mjs_methods)}
}}
"""
    (pkg_dir / "dist" / "index.mjs").write_text(mjs_src, encoding="utf-8")

    dts_src = f"""export const DEFAULT_BASE_URL: string;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions {{ apiKey?: string; baseUrl?: string; timeoutMs?: number; fetchImpl?: typeof fetch; }}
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

- OpenAPI 3.1: `https://api.{slug}.dev/openapi.json`
- Postman v2.1: `https://{slug}.dev/postman.json`
- Bruno v1: `https://{slug}.dev/bruno.json`
"""
    (pkg_dir / "README.md").write_text(readme, encoding="utf-8")


def write_python_package(slug: str, title: str, sig_hdr: str, desc: str, base_url: str, version: str, ops: list[dict]) -> None:
    pkg_dir = ROOT / "python" / "packages" / f"isomerica-{slug}"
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
OpenAPI = "https://api.{slug}.dev/openapi.json"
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
from typing import Mapping, Optional, Union

SIGNATURE_HEADERS = {tuple(sig_aliases)!r}
_HEX64 = re.compile(r"^[0-9a-f]{{64}}$")


def verify_hook_signature(
    raw_body: Union[bytes, str],
    headers: Mapping[str, str],
    secret: str,
    tolerance_sec: int = 300,
    now_unix: Optional[int] = None,
) -> bool:
    if not secret:
        return False
    norm = {{k.lower(): v.strip() for k, v in (headers or {{}}).items() if isinstance(v, str)}}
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
        parts = {{}}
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
            path_expr = path_expr.replace("{" + p + "}", f"{{urllib.parse.quote(str({sn}), safe='')}}")
        py_methods.append(f'''    def {m}({sig_str}) -> Any:
        """{doc}"""
        return self.request("{op['method']}", f"{path_expr}", query=query, body=body, headers=headers, raw=raw)''')

    client_py = f'''"""Auto-generated zero-dependency Python client for {slug}.dev (MIT License)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = {base_url!r}


class IsomericaAPIError(Exception):
    def __init__(self, status: int, message: str, body: Any = None) -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class {title}Client:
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
            clean = {{k: v for k, v in query.items() if v is not None}}
            if clean:
                url = url + "?" + urllib.parse.urlencode(clean)
        hdrs = dict(headers or {{}})
        if self.api_key and "Authorization" not in hdrs:
            hdrs["Authorization"] = f"Bearer {{self.api_key}}"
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
            msg = parsed.get("error", f"HTTP {{exc.code}}") if isinstance(parsed, dict) else f"HTTP {{exc.code}}"
            raise IsomericaAPIError(exc.code, str(msg), parsed) from exc

{chr(10).join(py_methods)}
'''
    (mod_dir / "client.py").write_text(client_py, encoding="utf-8")

    init_py = f'''from .client import DEFAULT_BASE_URL, IsomericaAPIError, {title}Client
from .webhook import SIGNATURE_HEADERS, verify_hook_signature

__all__ = ["DEFAULT_BASE_URL", "SIGNATURE_HEADERS", "IsomericaAPIError", "{title}Client", "verify_hook_signature"]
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


def write_make_blueprint(slug: str, title: str, base_url: str, ops: list[dict]) -> None:
    make_dir = ROOT / "connectors" / "make"
    make_dir.mkdir(parents=True, exist_ok=True)
    primary = next((o for o in ops if o["method"] == "POST" and "/v1/" in o["path"] and "{" not in o["path"]), ops[0])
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
                    "url": f"{base_url}{primary['path']}",
                    "method": primary["method"].lower(),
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


def write_pipeline_make_blueprint() -> None:
    make_dir = ROOT / "connectors" / "make"
    make_dir.mkdir(parents=True, exist_ok=True)
    stages = [
        (1, "SieveHook Verify & Dedup", "https://api.sievehook.dev/v1/ingest"),
        (2, "MapHook Declarative Transform", "https://api.maphook.dev/v1/map"),
        (3, "JoinHook Multi-Event Barrier", "https://api.joinhook.dev/v1/barriers"),
        (4, "SpoolHook Durable Delivery", "https://api.spoolhook.dev/v1/events"),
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


def write_zapier_app(slug: str, title: str, base_url: str, version: str, ops: list[dict]) -> None:
    zdir = ROOT / "connectors" / "zapier" / slug
    (zdir / "triggers").mkdir(parents=True, exist_ok=True)
    (zdir / "creates").mkdir(parents=True, exist_ok=True)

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
    url: "{base_url}/v1/usage",
    headers: {{ Authorization: "Bearer {{{{bundle.authData.apiKey}}}}" }},
  }},
  connectionLabel: "{title} ({{{{bundle.authData.apiKey}}}})",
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

    create_ops = [o for o in ops if o["method"] == "POST" and "/v1/" in o["path"] and "{" not in o["path"] and "/billing/" not in o["path"] and "/auth/" not in o["path"]][:5]
    if not create_ops:
        create_ops = [{"py_name": "invoke_api", "summary": f"Call {title} API", "method": "GET", "path": "/healthz"}]
    create_requires = []
    for co in create_ops:
        ckey = co["py_name"]
        cj = f"""module.exports = {{
  key: "{ckey}",
  noun: "Request",
  display: {{
    label: {json.dumps(co['summary'][:60])},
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
        (zdir / "creates" / f"{ckey}.js").write_text(cj, encoding="utf-8")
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


def main() -> int:
    specs_dir = ROOT / "specs"
    specs_dir.mkdir(parents=True, exist_ok=True)
    use_cached = "--offline" in sys.argv
    total_ops = 0

    for slug, title, sig_hdr, desc in SERVICES:
        spec_path = specs_dir / f"{slug}.openapi.json"
        if use_cached and spec_path.exists():
            spec = json.loads(spec_path.read_text(encoding="utf-8"))
        else:
            spec = fetch_spec(slug)
            spec_path.write_text(json.dumps(spec, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        version = str((spec.get("info") or {}).get("version") or "0.1.0")
        base_url = server_url(spec, slug)
        ops = extract_ops(spec)
        total_ops += len(ops)
        write_ts_package(slug, title, sig_hdr, desc, base_url, version, ops)
        write_python_package(slug, title, sig_hdr, desc, base_url, version, ops)
        write_make_blueprint(slug, title, base_url, ops)
        write_zapier_app(slug, title, base_url, version, ops)
        print(f"generated {slug}: {len(ops)} ops ({base_url})")

    write_pipeline_make_blueprint()
    print(f"DONE: {len(SERVICES)} services, {total_ops} total operations, 16 Make blueprints, 15 Zapier apps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
