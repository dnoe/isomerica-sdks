# `@isomerica/railhook`

Zero-dependency TypeScript / ESM SDK for [railhook.dev](https://railhook.dev) — Rail EDI 404/417/CLM, AEI tag decode & EVN validation webhooks.

```js
import { RailHookClient, verifyHookSignature } from "@isomerica/railhook";

const client = new RailHookClient({ apiKey: process.env.RAILHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.railhook.dev/openapi.json`
- Postman v2.1: `https://railhook.dev/postman.json`
- Bruno v1: `https://railhook.dev/bruno.json`
