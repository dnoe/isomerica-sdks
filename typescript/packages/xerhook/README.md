# `@isomerica/xerhook`

Zero-dependency TypeScript / ESM SDK for [xerhook.dev](https://xerhook.dev) — Primavera P6 .xer schedule parsing, diffing & DCMA 14-point audit.

```js
import { XerHookClient, verifyHookSignature } from "@isomerica/xerhook";

const client = new XerHookClient({ apiKey: process.env.XERHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.xerhook.dev/openapi.json`
- Postman v2.1: `https://xerhook.dev/postman.json`
- Bruno v1: `https://xerhook.dev/bruno.json`
