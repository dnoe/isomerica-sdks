# `@isomerica/cargohook`

Zero-dependency TypeScript / ESM SDK for [cargohook.dev](https://cargohook.dev) — IATA Cargo-IMP / ONE Record air freight EDI API.

```js
import { CargoHookClient, verifyHookSignature } from "@isomerica/cargohook";

const client = new CargoHookClient({ apiKey: process.env.CARGOHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.cargohook.dev/openapi.json`
- Postman v2.1: `https://cargohook.dev/postman.json`
- Bruno v1: `https://cargohook.dev/bruno.json`
