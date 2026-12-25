# `@isomerica/ledeshook`

Zero-dependency TypeScript / ESM SDK for [ledeshook.dev](https://ledeshook.dev) — LEDES 1998B/2000/XML legal e-billing validation & conversion.

```js
import { LedesHookClient, verifyHookSignature } from "@isomerica/ledeshook";

const client = new LedesHookClient({ apiKey: process.env.LEDESHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.ledeshook.dev/openapi.json`
- Postman v2.1: `https://ledeshook.dev/postman.json`
- Bruno v1: `https://ledeshook.dev/bruno.json`
