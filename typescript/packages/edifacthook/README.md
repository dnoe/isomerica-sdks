# `@isomerica/edifacthook`

Zero-dependency TypeScript / ESM SDK for [edifacthook.dev](https://edifacthook.dev) — UN/EDIFACT parsing, DCSA conversion & CONTRL/APERAK acks.

```js
import { EdifactHookClient, verifyHookSignature } from "@isomerica/edifacthook";

const client = new EdifactHookClient({ apiKey: process.env.EDIFACTHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.edifacthook.dev/openapi.json`
- Postman v2.1: `https://edifacthook.dev/postman.json`
- Bruno v1: `https://edifacthook.dev/bruno.json`
