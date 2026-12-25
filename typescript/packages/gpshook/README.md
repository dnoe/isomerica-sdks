# `@isomerica/gpshook`

Zero-dependency TypeScript / ESM SDK for [gpshook.dev](https://gpshook.dev) — GPS fleet tracker telemetry & derived event webhooks.

```js
import { GpsHookClient, verifyHookSignature } from "@isomerica/gpshook";

const client = new GpsHookClient({ apiKey: process.env.GPSHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.gpshook.dev/openapi.json`
- Postman v2.1: `https://gpshook.dev/postman.json`
- Bruno v1: `https://gpshook.dev/bruno.json`
