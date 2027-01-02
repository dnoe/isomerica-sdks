# Isomerica SDKs & No-Code Connectors (MIT License)

Auto-generated **zero-dependency** typed TypeScript/ESM and Python SDKs, **Make.com** scenario blueprints, and **Zapier Platform CLI** app definitions for all 18 [isomerica labs](https://isomerica.net) `*hook.dev` APIs — generated straight from live `openapi.json` specs (`747` typed operations).

## Included Services (18)

| Service | TypeScript / ESM | Python | Postman v2.1 | Bruno v1 |
|---|---|---|---|---|
| [`record88.dev`](https://record88.dev) | `@isomerica/record88` | `isomerica-record88` | [`/postman.json`](https://record88.dev/postman.json) | [`/bruno.json`](https://record88.dev/bruno.json) |
| [`zughook.dev`](https://zughook.dev) | `@isomerica/zughook` | `isomerica-zughook` | [`/postman.json`](https://zughook.dev/postman.json) | [`/bruno.json`](https://zughook.dev/bruno.json) |
| [`as2hook.dev`](https://as2hook.dev) | `@isomerica/as2hook` | `isomerica-as2hook` | [`/postman.json`](https://as2hook.dev/postman.json) | [`/bruno.json`](https://as2hook.dev/bruno.json) |
| [`x12hook.dev`](https://x12hook.dev) | `@isomerica/x12hook` | `isomerica-x12hook` | [`/postman.json`](https://x12hook.dev/postman.json) | [`/bruno.json`](https://x12hook.dev/bruno.json) |
| [`cargohook.dev`](https://cargohook.dev) | `@isomerica/cargohook` | `isomerica-cargohook` | [`/postman.json`](https://cargohook.dev/postman.json) | [`/bruno.json`](https://cargohook.dev/bruno.json) |
| [`edifacthook.dev`](https://edifacthook.dev) | `@isomerica/edifacthook` | `isomerica-edifacthook` | [`/postman.json`](https://edifacthook.dev/postman.json) | [`/bruno.json`](https://edifacthook.dev/bruno.json) |
| [`gpshook.dev`](https://gpshook.dev) | `@isomerica/gpshook` | `isomerica-gpshook` | [`/postman.json`](https://gpshook.dev/postman.json) | [`/bruno.json`](https://gpshook.dev/bruno.json) |
| [`ledeshook.dev`](https://ledeshook.dev) | `@isomerica/ledeshook` | `isomerica-ledeshook` | [`/postman.json`](https://ledeshook.dev/postman.json) | [`/bruno.json`](https://ledeshook.dev/bruno.json) |
| [`ocpphook.dev`](https://ocpphook.dev) | `@isomerica/ocpphook` | `isomerica-ocpphook` | [`/postman.json`](https://ocpphook.dev/postman.json) | [`/bruno.json`](https://ocpphook.dev/bruno.json) |
| [`cxmlhook.dev`](https://cxmlhook.dev) | `@isomerica/cxmlhook` | `isomerica-cxmlhook` | [`/postman.json`](https://cxmlhook.dev/postman.json) | [`/bruno.json`](https://cxmlhook.dev/bruno.json) |
| [`xerhook.dev`](https://xerhook.dev) | `@isomerica/xerhook` | `isomerica-xerhook` | [`/postman.json`](https://xerhook.dev/postman.json) | [`/bruno.json`](https://xerhook.dev/bruno.json) |
| [`spoolhook.dev`](https://spoolhook.dev) | `@isomerica/spoolhook` | `isomerica-spoolhook` | [`/postman.json`](https://spoolhook.dev/postman.json) | [`/bruno.json`](https://spoolhook.dev/bruno.json) |
| [`sievehook.dev`](https://sievehook.dev) | `@isomerica/sievehook` | `isomerica-sievehook` | [`/postman.json`](https://sievehook.dev/postman.json) | [`/bruno.json`](https://sievehook.dev/bruno.json) |
| [`maphook.dev`](https://maphook.dev) | `@isomerica/maphook` | `isomerica-maphook` | [`/postman.json`](https://maphook.dev/postman.json) | [`/bruno.json`](https://maphook.dev/bruno.json) |
| [`joinhook.dev`](https://joinhook.dev) | `@isomerica/joinhook` | `isomerica-joinhook` | [`/postman.json`](https://joinhook.dev/postman.json) | [`/bruno.json`](https://joinhook.dev/bruno.json) |
| [`epcishook.dev`](https://epcishook.dev) | `@isomerica/epcishook` | `isomerica-epcishook` | [`/postman.json`](https://epcishook.dev/postman.json) | [`/bruno.json`](https://epcishook.dev/bruno.json) |
| [`railhook.dev`](https://railhook.dev) | `@isomerica/railhook` | `isomerica-railhook` | [`/postman.json`](https://railhook.dev/postman.json) | [`/bruno.json`](https://railhook.dev/bruno.json) |
| [`dpphook.dev`](https://dpphook.dev) | `@isomerica/dpphook` | `isomerica-dpphook` | [`/postman.json`](https://dpphook.dev/postman.json) | [`/bruno.json`](https://dpphook.dev/bruno.json) |

## Webhook Signature Verification

Every TypeScript SDK exports `verifyHookSignature` (sync `node:crypto` `timingSafeEqual`) and `verifyHookSignatureAsync` (WebCrypto for Edge/Workers/Deno). Every Python SDK exports `verify_hook_signature` (`hmac.compare_digest`). All accept `X-Hook-Signature`, `X-Webhook-Signature`, and the service-specific `X-<Service>Hook-Signature` header (`t=<unix>,v1=<hex>` or fallback `X-Hook-Timestamp` + `sha256=<hex>`).

## No-Code Connectors

- **Make.com:** [`connectors/make/`](connectors/make/) — 18 per-service scenario blueprints plus `00-webhook-pipeline-blueprint.json` (`SieveHook -> MapHook -> JoinHook -> SpoolHook`).
- **Zapier Platform CLI:** [`connectors/zapier/`](connectors/zapier/) — 18 ready-to-push Zapier CLI apps (`authentication.js`, webhook trigger, and API actions).
- **Postman v2.1 Collections:** [`postman/`](postman/) — 18 verified collections plus `scripts/export_postman.py`.
- **n8n Templates:** [`github.com/dnoe/isomerica-n8n-templates`](https://github.com/dnoe/isomerica-n8n-templates).

## Regenerate & Test

```bash
python3 scripts/generate.py
python3 tests/test_python_sdks.py
node --test tests/test_ts_and_connectors.mjs
```
