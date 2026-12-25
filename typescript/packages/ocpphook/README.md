# `@isomerica/ocpphook`

Zero-dependency TypeScript / ESM SDK for [ocpphook.dev](https://ocpphook.dev) — OCPP 1.6J/2.0.1 EV charger gateway & session webhooks.

```js
import { OcppHookClient, verifyHookSignature } from "@isomerica/ocpphook";

const client = new OcppHookClient({ apiKey: process.env.OCPPHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.ocpphook.dev/openapi.json`
- Postman v2.1: `https://ocpphook.dev/postman.json`
- Bruno v1: `https://ocpphook.dev/bruno.json`
