# `@isomerica/sievehook`

Zero-dependency TypeScript / ESM SDK for [sievehook.dev](https://sievehook.dev) — Inbound webhook signature verification, dedup & filtering.

```js
import { SieveHookClient, verifyHookSignature } from "@isomerica/sievehook";

const client = new SieveHookClient({ apiKey: process.env.SIEVEHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.sievehook.dev/openapi.json`
- Postman v2.1: `https://sievehook.dev/postman.json`
- Bruno v1: `https://sievehook.dev/bruno.json`
