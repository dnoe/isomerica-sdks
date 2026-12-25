# `@isomerica/maphook`

Zero-dependency TypeScript / ESM SDK for [maphook.dev](https://maphook.dev) — Zero-float declarative JSON transformation & fan-out API.

```js
import { MapHookClient, verifyHookSignature } from "@isomerica/maphook";

const client = new MapHookClient({ apiKey: process.env.MAPHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.maphook.dev/openapi.json`
- Postman v2.1: `https://maphook.dev/postman.json`
- Bruno v1: `https://maphook.dev/bruno.json`
