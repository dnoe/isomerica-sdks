# `@isomerica/as2hook`

Zero-dependency TypeScript / ESM SDK for [as2hook.dev](https://as2hook.dev) — Managed AS2 trading partner gateway & MDN audit API.

```js
import { AS2HookClient, verifyHookSignature } from "@isomerica/as2hook";

const client = new AS2HookClient({ apiKey: process.env.AS2HOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.as2hook.dev/openapi.json`
- Postman v2.1: `https://as2hook.dev/postman.json`
- Bruno v1: `https://as2hook.dev/bruno.json`
