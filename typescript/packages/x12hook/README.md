# `@isomerica/x12hook`

Zero-dependency TypeScript / ESM SDK for [x12hook.dev](https://x12hook.dev) — ANSI X12 EDI parsing, generation, 997/999 acks & GS1-128 labels.

```js
import { X12HookClient, verifyHookSignature } from "@isomerica/x12hook";

const client = new X12HookClient({ apiKey: process.env.X12HOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.x12hook.dev/openapi.json`
- Postman v2.1: `https://x12hook.dev/postman.json`
- Bruno v1: `https://x12hook.dev/bruno.json`
