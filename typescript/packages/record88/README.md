# `@isomerica/record88`

Zero-dependency TypeScript / ESM SDK for [record88.dev](https://record88.dev) — BAI2 / MT940 / camt.053 / ACH & pain.001 banking webhooks.

```js
import { Record88Client, verifyHookSignature } from "@isomerica/record88";

const client = new Record88Client({ apiKey: process.env.RECORD88_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.record88.dev/openapi.json`
- Postman v2.1: `https://record88.dev/postman.json`
- Bruno v1: `https://record88.dev/bruno.json`
