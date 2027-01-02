# `@isomerica/dpphook`

Zero-dependency TypeScript / ESM SDK for [dpphook.dev](https://dpphook.dev) — EU Battery Passport (Reg (EU) 2023/1542) & ESPR DPP validator, role splitter & QR API.

```js
import { DPPHookClient, verifyHookSignature } from "@isomerica/dpphook";

const client = new DPPHookClient({ apiKey: process.env.DPPHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.dpphook.dev/openapi.json`
- Postman v2.1: `https://dpphook.dev/postman.json`
- Bruno v1: `https://dpphook.dev/bruno.json`
