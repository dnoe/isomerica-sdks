# `@isomerica/zughook`

Zero-dependency TypeScript / ESM SDK for [zughook.dev](https://zughook.dev) — ZUGFeRD 2.5 / XRechnung / EU e-invoicing & DATEV API.

```js
import { ZugHookClient, verifyHookSignature } from "@isomerica/zughook";

const client = new ZugHookClient({ apiKey: process.env.ZUGHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.zughook.dev/openapi.json`
- Postman v2.1: `https://zughook.dev/postman.json`
- Bruno v1: `https://zughook.dev/bruno.json`
