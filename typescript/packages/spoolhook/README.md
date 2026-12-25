# `@isomerica/spoolhook`

Zero-dependency TypeScript / ESM SDK for [spoolhook.dev](https://spoolhook.dev) — Zero-custody durable webhook queue, FIFO ordering & DLQ replay.

```js
import { SpoolHookClient, verifyHookSignature } from "@isomerica/spoolhook";

const client = new SpoolHookClient({ apiKey: process.env.SPOOLHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.spoolhook.dev/openapi.json`
- Postman v2.1: `https://spoolhook.dev/postman.json`
- Bruno v1: `https://spoolhook.dev/bruno.json`
