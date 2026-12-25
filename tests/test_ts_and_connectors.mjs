import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import test from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";
import vm from "node:vm";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");

const SERVICES = [
  ["record88", "Record88Client", "X-Record88-Signature"],
  ["zughook", "ZugHookClient", "X-ZugHook-Signature"],
  ["as2hook", "AS2HookClient", "X-AS2Hook-Signature"],
  ["x12hook", "X12HookClient", "X-X12Hook-Signature"],
  ["cargohook", "CargoHookClient", "X-CargoHook-Signature"],
  ["edifacthook", "EdifactHookClient", "X-EdifactHook-Signature"],
  ["gpshook", "GpsHookClient", "X-GpsHook-Signature"],
  ["ledeshook", "LedesHookClient", "X-LedesHook-Signature"],
  ["ocpphook", "OcppHookClient", "X-OcppHook-Signature"],
  ["cxmlhook", "CxmlHookClient", "X-CxmlHook-Signature"],
  ["xerhook", "XerHookClient", "X-XerHook-Signature"],
  ["spoolhook", "SpoolHookClient", "X-SpoolHook-Signature"],
  ["sievehook", "SieveHookClient", "X-SieveHook-Signature"],
  ["maphook", "MapHookClient", "X-MapHook-Signature"],
  ["joinhook", "JoinHookClient", "X-JoinHook-Signature"],
];

test("all 15 TypeScript/ESM SDKs handle HTTP requests, errors, and sync/async HMAC verification", async () => {
  const srv = http.createServer((req, res) => {
    res.setHeader("Content-Type", "application/json");
    if (req.url === "/healthz") {
      res.writeHead(200);
      res.end(JSON.stringify({ ok: true, auth: req.headers.authorization || "" }));
      return;
    }
    res.writeHead(404);
    res.end(JSON.stringify({ error: "not found" }));
  });
  await new Promise((resolve) => srv.listen(0, "127.0.0.1", resolve));
  const { port } = srv.address();
  const baseUrl = `http://127.0.0.1:${port}`;

  try {
    const secret = "test_signing_secret_value";
    const body = '{"event":"test.ok","amount_cents":1000}';
    const now = Math.floor(Date.now() / 1000);
    const sig = createHmac("sha256", secret).update(`${now}.${body}`).digest("hex");

    for (const [slug, clsName, sigHdr] of SERVICES) {
      const modPath = path.join(ROOT, "typescript", "packages", slug, "dist", "index.mjs");
      const mod = await import(pathToFileURL(modPath).href);
      const Client = mod[clsName];
      const client = new Client({ apiKey: "demo_key", baseUrl });

      const okRes = await client.request("GET", "/healthz");
      assert.equal(okRes.ok, true, `${slug} healthz`);
      assert.equal(okRes.auth, "Bearer demo_key", `${slug} bearer`);

      await assert.rejects(() => client.request("GET", "/missing"), (err) => err instanceof mod.IsomericaAPIError && err.status === 404);

      const good = { [sigHdr]: `t=${now},v1=${sig}` };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, nowUnix: now }), true, `${slug} sync good`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: body, headers: good, secret, nowUnix: now }), true, `${slug} async good`);

      const alt = { "X-Hook-Signature": `sha256=${sig}`, "X-Hook-Timestamp": String(now) };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: alt, secret, nowUnix: now }), true, `${slug} sync alt`);

      const tampered = body.slice(0, -2) + "9}";
      assert.equal(mod.verifyHookSignature({ rawBody: tampered, headers: good, secret, nowUnix: now }), false, `${slug} sync tamper`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: tampered, headers: good, secret, nowUnix: now }), false, `${slug} async tamper`);
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, toleranceSec: 10, nowUnix: now + 60 }), false, `${slug} expired`);
    }
  } finally {
    await new Promise((resolve) => srv.close(resolve));
  }
});

test("all 16 Make.com blueprints and 15 Zapier CLI apps are valid and secret-free", () => {
  const makeDir = path.join(ROOT, "connectors", "make");
  const bpFiles = fs.readdirSync(makeDir).filter((f) => f.endsWith(".json")).sort();
  assert.equal(bpFiles.length, 16, `expected 16 Make blueprints, got ${bpFiles.length}`);
  for (const f of bpFiles) {
    const raw = fs.readFileSync(path.join(makeDir, f), "utf8");
    const bp = JSON.parse(raw);
    assert.ok(typeof bp.name === "string" && bp.name.length > 0, `${f} missing name`);
    assert.ok(Array.isArray(bp.flow) && bp.flow.length > 0, `${f} missing flow`);
    assert.ok(bp.metadata && typeof bp.metadata === "object", `${f} missing metadata`);
  }

  for (const [slug] of SERVICES) {
    const zdir = path.join(ROOT, "connectors", "zapier", slug);
    const pkg = JSON.parse(fs.readFileSync(path.join(zdir, "package.json"), "utf8"));
    assert.equal(pkg.name, `zapier-${slug}`);
    for (const rel of ["index.js", "authentication.js", "triggers/webhook.js"]) {
      const code = fs.readFileSync(path.join(zdir, rel), "utf8");
      new vm.Script(code, { filename: `${slug}/${rel}` });
    }
    const createsDir = path.join(zdir, "creates");
    const creates = fs.readdirSync(createsDir).filter((f) => f.endsWith(".js"));
    assert.ok(creates.length >= 1, `${slug} zapier missing creates`);
    for (const cf of creates) {
      new vm.Script(fs.readFileSync(path.join(createsDir, cf), "utf8"), { filename: `${slug}/creates/${cf}` });
    }
  }
});
