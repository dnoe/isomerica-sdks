# `@isomerica/epcishook`

Zero-dependency TypeScript / ESM SDK for [epcishook.dev](https://epcishook.dev) — GS1 EPCIS 2.0/1.2 XML & JSON-LD supply-chain event webhooks.

```js
import { EpcisHookClient, verifyHookSignature } from "@isomerica/epcishook";

const client = new EpcisHookClient({ apiKey: process.env.EPCISHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.epcishook.dev/openapi.json`
- Postman v2.1: `https://epcishook.dev/postman.json`
- Bruno v1: `https://epcishook.dev/bruno.json`
