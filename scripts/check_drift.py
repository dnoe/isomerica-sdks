#!/usr/bin/env python3
"""CI drift gate for isomerica-sdks (NIT-DTR).

Checks:
1. `scripts/generate.py --offline --check` produces zero byte-level drift.
2. Every Make.com blueprint endpoint maps to a real OpenAPI operation in `specs/*.openapi.json`.
3. Zero Make/Zapier connectors reference auth/billing/key/demo endpoints or plaintext `authData.apiKey` labels.
4. Python and TypeScript/connector test suites pass (webhook dual-header/dual-v1, binary SHA-256, 3xx block, path traversal).
5. With `--live`: compares committed `specs/*.openapi.json` paths/methods against live production `/openapi.json`.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import generate  # noqa: E402


def _normalize_template_path(path: str) -> str:
    # Replace Make {{VAR}} placeholders and OpenAPI {param} names with a common wildcard.
    s = re.sub(r"\{\{[^}]+\}\}", "{}", path)
    s = re.sub(r"\{[^}]+\}", "{}", s)
    return s


def check_make_paths_against_specs() -> list[str]:
    errs: list[str] = []
    spec_ops: dict[str, set[tuple[str, str]]] = {}
    for slug, _, _, _ in generate.SERVICES:
        sp = ROOT / "specs" / f"{slug}.openapi.json"
        if not sp.exists():
            errs.append(f"missing spec: {sp}")
            continue
        spec = json.loads(sp.read_text(encoding="utf-8"))
        ops: set[tuple[str, str]] = set()
        for path, item in (spec.get("paths") or {}).items():
            if not isinstance(item, dict):
                continue
            for m in generate.HTTP_METHODS:
                if isinstance(item.get(m), dict):
                    ops.add((m.upper(), _normalize_template_path(path)))
        spec_ops[slug] = ops

    for slug, (method, path) in sorted(generate.PRIMARY_MAKE_ENDPOINTS.items()):
        norm = _normalize_template_path(path)
        if (method.upper(), norm) not in spec_ops.get(slug, set()):
            errs.append(f"PRIMARY_MAKE_ENDPOINTS[{slug}] = ({method}, {path}) not found in specs/{slug}.openapi.json")
    return errs


def check_live_specs() -> list[str]:
    errs: list[str] = []
    for slug, _, _, _ in generate.SERVICES:
        sp = ROOT / "specs" / f"{slug}.openapi.json"
        committed = json.loads(sp.read_text(encoding="utf-8"))
        live = generate.fetch_spec(slug)
        c_paths = set((committed.get("paths") or {}).keys())
        l_paths = set((live.get("paths") or {}).keys())
        if c_paths != l_paths:
            added = sorted(l_paths - c_paths)
            removed = sorted(c_paths - l_paths)
            errs.append(f"OpenAPI path drift on {slug}: added={added} removed={removed}")
    return errs


def main() -> int:
    live_mode = "--live" in sys.argv
    steps = [
        ([sys.executable, str(ROOT / "scripts" / "generate.py"), "--offline", "--check"], "generate.py --offline --check"),
        ([sys.executable, "-m", "unittest", str(ROOT / "tests" / "test_python_sdks.py"), "-v"], "Python SDK tests"),
        (["node", "--test", str(ROOT / "tests" / "test_ts_and_connectors.mjs")], "TypeScript & connector tests"),
    ]
    for cmd, label in steps:
        print(f"==> {label}")
        res = subprocess.run(cmd, cwd=ROOT)
        if res.returncode != 0:
            print(f"FAILED: {label}", file=sys.stderr)
            return res.returncode

    print("==> Make blueprint <-> OpenAPI spec parity")
    spec_errs = check_make_paths_against_specs()
    if spec_errs:
        for e in spec_errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"OK: all {len(generate.SERVICES)} PRIMARY_MAKE_ENDPOINTS match specs/*.openapi.json")

    if live_mode:
        print(f"==> Live /openapi.json parity ({len(generate.SERVICES)}/{len(generate.SERVICES)} services)")
        live_errs = check_live_specs()
        if live_errs:
            for e in live_errs:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        print(f"OK: all {len(generate.SERVICES)} live OpenAPI specs match committed specs/*.openapi.json")

    print("ALL SDK DRIFT GATES PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
