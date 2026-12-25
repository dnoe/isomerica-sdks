# `@isomerica/cxmlhook`

Zero-dependency TypeScript / ESM SDK for [cxmlhook.dev](https://cxmlhook.dev) — cXML 1.2 & SAP OCI PunchOut, PO, ASN & Invoice gateway.

```js
import { CxmlHookClient, verifyHookSignature } from "@isomerica/cxmlhook";

const client = new CxmlHookClient({ apiKey: process.env.CXMLHOOK_API_KEY });
const health = await client.request("GET", "/healthz");
```

- OpenAPI 3.1: `https://api.cxmlhook.dev/openapi.json`
- Postman v2.1: `https://cxmlhook.dev/postman.json`
- Bruno v1: `https://cxmlhook.dev/bruno.json`
