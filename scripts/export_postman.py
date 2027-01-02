#!/usr/bin/env python3
"""Fetch, validate, snapshot, and optionally sync Postman v2.1 collections
from all active isomerica labs *hook.dev APIs."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "postman"

SERVICES = [
    ("record88", "https://record88.dev/postman.json"),
    ("zughook", "https://zughook.dev/postman.json"),
    ("as2hook", "https://as2hook.dev/postman.json"),
    ("x12hook", "https://x12hook.dev/postman.json"),
    ("cargohook", "https://cargohook.dev/postman.json"),
    ("edifacthook", "https://edifacthook.dev/postman.json"),
    ("gpshook", "https://gpshook.dev/postman.json"),
    ("ledeshook", "https://ledeshook.dev/postman.json"),
    ("ocpphook", "https://ocpphook.dev/postman.json"),
    ("cxmlhook", "https://cxmlhook.dev/postman.json"),
    ("xerhook", "https://xerhook.dev/postman.json"),
    ("spoolhook", "https://spoolhook.dev/postman.json"),
    ("sievehook", "https://sievehook.dev/postman.json"),
    ("maphook", "https://maphook.dev/postman.json"),
    ("joinhook", "https://joinhook.dev/postman.json"),
    ("epcishook", "https://epcishook.dev/postman.json"),
    ("railhook", "https://railhook.dev/postman.json"),
    ("dpphook", "https://dpphook.dev/postman.json"),
]


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "isomerica-postman-export/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def count_items(items: list) -> int:
    total = 0
    for it in items:
        if "item" in it and isinstance(it["item"], list):
            total += count_items(it["item"])
        else:
            total += 1
    return total


def sync_to_postman(api_key: str, workspace_id: str, collection: dict) -> str:
    payload = json.dumps({"collection": collection}).encode("utf-8")
    url = f"https://api.getpostman.com/collections?workspace={workspace_id}" if workspace_id else "https://api.getpostman.com/collections"
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"X-Api-Key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return str((res.get("collection") or {}).get("uid") or "")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    api_key = os.environ.get("POSTMAN_API_KEY", "").strip()
    workspace_id = os.environ.get("POSTMAN_WORKSPACE_ID", "").strip()
    rows = []
    failed = []

    for slug, url in SERVICES:
        try:
            col = fetch_json(url)
            info = col.get("info") or {}
            if not info.get("schema"):
                raise ValueError("missing info.schema")
            n = count_items(col.get("item") or [])
            if n <= 0:
                raise ValueError("collection has 0 request items")
            dest = OUT_DIR / f"{slug}.postman_collection.json"
            dest.write_text(json.dumps(col, indent=2) + "\n", encoding="utf-8")
            synced = ""
            if api_key:
                synced = f" | synced uid={sync_to_postman(api_key, workspace_id, col)}"
            print(f"OK {slug}: {n} requests -> {dest.relative_to(ROOT)}{synced}")
            rows.append((slug, url, n, dest.name))
        except Exception as exc:
            print(f"FAIL {slug} ({url}): {exc}", file=sys.stderr)
            failed.append(slug)

    readme = [
        "# isomerica labs Postman v2.1 Collections",
        "",
        "Snapshot of all active `*hook.dev` Postman v2.1 collections for direct import or automated sync to the official **isomerica labs** Postman API Network workspace.",
        "",
        "## Refresh & Optional Workspace Sync",
        "",
        "```bash",
        "python3 scripts/export_postman.py",
        "# Optional: sync directly into a Postman workspace",
        "POSTMAN_API_KEY=... POSTMAN_WORKSPACE_ID=... python3 scripts/export_postman.py",
        "```",
        "",
        "| Service | Requests | Live URL | Snapshot |",
        "|---|---:|---|---|",
    ]
    for slug, url, n, fname in rows:
        readme.append(f"| `{slug}` | {n} | [{url}]({url}) | [`{fname}`]({fname}) |")
    (OUT_DIR / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    if failed:
        print(f"Failed collections: {failed}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
