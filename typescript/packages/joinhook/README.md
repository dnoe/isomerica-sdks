# `@isomerica/joinhook`

Zero-dependency TypeScript / ESM SDK for [joinhook.dev](https://joinhook.dev) — Stateful multi-webhook join barriers & exception resolution.

```js
import { JoinHookClient, verifyHookSignature } from "@isomerica/joinhook";

const client = new JoinHookClient({ apiKey: process.env.JOINHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.joinhook.dev/openapi.json`
- Postman v2.1: `https://joinhook.dev/postman.json`
- Bruno v1: `https://joinhook.dev/bruno.json`
