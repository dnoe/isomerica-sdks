import assert from "node:assert/strict";
import { createHash, createHmac } from "node:crypto";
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
  ["epcishook", "EpcisHookClient", "X-EPCISHook-Signature"],
  ["railhook", "RailHookClient", "X-RailHook-Signature"],
  ["dpphook", "DPPHookClient", "X-DPPHook-Signature"],
];

const SUITE_AUTH_SERVICES = new Set(["sievehook", "maphook", "joinhook", "spoolhook", "dpphook"]);
const BINARY_SAMPLE = Uint8Array.from([0x25, 0x50, 0x44, 0x46, 0x2d, 0x31, 0x2e, 0x37, 0x00, 0xff, 0xfe, 0x80, 0x81, 0xc3, 0x28, 0x29]);
const FORBIDDEN_CONNECTOR_FRAGMENTS = ["/auth/", "/keys/", "/billing/", "/account/", "/signup", "/shares", "/receipts/issue", "/demo/"];

test("all TypeScript/ESM SDKs handle security guards, binary responses, and sync/async HMAC verification", async () => {
  let redirectTargetSawAuth = false;
  const targetSrv = http.createServer((req, res) => {
    if (req.headers.authorization) redirectTargetSawAuth = true;
    res.setHeader("Content-Type", "application/json");
    res.writeHead(200);
    res.end(JSON.stringify({ leaked: true }));
  });
  await new Promise((resolve) => targetSrv.listen(0, "127.0.0.1", resolve));
  const targetUrl = `http://127.0.0.1:${targetSrv.address().port}`;

  const srv = http.createServer((req, res) => {
    if (req.url === "/healthz") {
      res.setHeader("Content-Type", "application/json");
      res.writeHead(200);
      res.end(JSON.stringify({ ok: true, auth: req.headers.authorization || "" }));
      return;
    }
    if (req.url === "/redirect-cross") {
      res.writeHead(302, { Location: `${targetUrl}/steal` });
      res.end();
      return;
    }
    if (req.url === "/binary.pdf") {
      res.setHeader("Content-Type", "application/pdf");
      res.writeHead(200);
      res.end(Buffer.from(BINARY_SAMPLE));
      return;
    }
    if (req.url === "/bundle.tar.zst") {
      res.setHeader("Content-Type", "application/zstd");
      res.writeHead(200);
      res.end(Buffer.from(BINARY_SAMPLE));
      return;
    }
    if (req.url === "/oversize") {
      res.setHeader("Content-Type", "application/octet-stream");
      res.writeHead(200);
      res.end(Buffer.alloc(2048, 0x41));
      return;
    }
    res.setHeader("Content-Type", "application/json");
    res.writeHead(404);
    res.end(JSON.stringify({ error: "not found" }));
  });
  await new Promise((resolve) => srv.listen(0, "127.0.0.1", resolve));
  const { port } = srv.address();
  const baseUrl = `http://127.0.0.1:${port}`;
  const wantSha = createHash("sha256").update(BINARY_SAMPLE).digest("hex");

  try {
    const secret = "test_signing_secret_value";
    const body = '{"event":"test.ok","amount_cents":1000}';
    const now = Math.floor(Date.now() / 1000);
    const sig = createHmac("sha256", secret).update(`${now}.${body}`).digest("hex");
    const otherSig = createHmac("sha256", "previous_secret").update(`${now}.${body}`).digest("hex");
    const rawZugSig = createHmac("sha256", secret).update(body).digest("hex");

    for (const [slug, clsName, sigHdr] of SERVICES) {
      const modPath = path.join(ROOT, "typescript", "packages", slug, "dist", "index.mjs");
      const mod = await import(pathToFileURL(modPath).href);
      const Client = mod[clsName];
      if (slug === "record88") {
        assert.equal(mod.DEFAULT_BASE_URL, "https://record88.dev", "record88 apex URL");
      }

      assert.throws(() => new Client({ apiKey: "bad\r\nX-Injected: 1", baseUrl }), TypeError);

      const client = new Client({ apiKey: "demo_key", baseUrl, maxResponseBytes: 1024 });

      const okRes = await client.request("GET", "/healthz");
      assert.equal(okRes.ok, true, `${slug} healthz`);
      assert.equal(okRes.auth, "Bearer demo_key", `${slug} bearer`);

      // Cross-origin redirect must fail closed without forwarding Authorization.
      redirectTargetSawAuth = false;
      await assert.rejects(() => client.request("GET", "/redirect-cross"));
      assert.equal(redirectTargetSawAuth, false, `${slug} redirect must not leak auth`);

      // Origin hijack / double-slash / backslash / control chars rejected before fetch.
      for (const badPath of ["@attacker.example/x", "//attacker.example/x", "/ok\\bad", "/bad\r\n"]) {
        await assert.rejects(() => client.request("GET", badPath), TypeError, `${slug} bad path ${badPath}`);
      }

      // Binary integrity preserved.
      for (const bp of ["/binary.pdf", "/bundle.tar.zst"]) {
        const raw = await client.request("GET", bp);
        assert.ok(raw instanceof Uint8Array, `${slug} ${bp} Uint8Array`);
        assert.equal(createHash("sha256").update(raw).digest("hex"), wantSha, `${slug} ${bp} sha256`);
      }
      const rawJson = await client.request("GET", "/healthz", { raw: true });
      assert.ok(rawJson instanceof Uint8Array, `${slug} raw=true Uint8Array`);

      // Bounded response size enforced.
      await assert.rejects(() => client.request("GET", "/oversize"), /maxResponseBytes/);

      await assert.rejects(() => client.request("GET", "/missing"), (err) => err instanceof mod.IsomericaAPIError && err.status === 404);

      const good = { [sigHdr]: `t=${now},v1=${sig}` };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, nowUnix: now }), true, `${slug} sync good`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: body, headers: good, secret, nowUnix: now }), true, `${slug} async good`);

      const alt = { "X-Hook-Signature": `sha256=${sig}`, "X-Hook-Timestamp": String(now) };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: alt, secret, nowUnix: now }), true, `${slug} sync alt`);

      // ZugHook dual-header: raw-hex service header alongside X-Hook-Signature t=...,v1=...
      const dualHdr = { [sigHdr]: rawZugSig, "X-Hook-Signature": `t=${now},v1=${sig}` };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: dualHdr, secret, nowUnix: now }), true, `${slug} sync dual header`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: body, headers: dualHdr, secret, nowUnix: now }), true, `${slug} async dual header`);

      // SpoolHook dual-v1 rotation
      const dualV1First = { [sigHdr]: `t=${now},v1=${sig},v1=${otherSig}` };
      const dualV1Second = { [sigHdr]: `t=${now},v1=${otherSig},v1=${sig}` };
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: dualV1First, secret, nowUnix: now }), true, `${slug} dual v1 first`);
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: dualV1Second, secret, nowUnix: now }), true, `${slug} dual v1 second`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: body, headers: dualV1Second, secret, nowUnix: now }), true, `${slug} async dual v1 second`);

      // toleranceSec=0 enforces replay check; negative throws RangeError.
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, toleranceSec: 0, nowUnix: now }), true, `${slug} tol=0 exact`);
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, toleranceSec: 0, nowUnix: now + 1 }), false, `${slug} tol=0 stale`);
      assert.throws(() => mod.verifyHookSignature({ rawBody: body, headers: good, secret, toleranceSec: -1, nowUnix: now }), RangeError);
      await assert.rejects(() => mod.verifyHookSignatureAsync({ rawBody: body, headers: good, secret, toleranceSec: -1, nowUnix: now }), RangeError);

      // Non-integer / leading-zero timestamps rejected.
      for (const badTs of ["0123", `${now}.0`, "0x123"]) {
        const badSig = createHmac("sha256", secret).update(`${badTs}.${body}`).digest("hex");
        assert.equal(mod.verifyHookSignature({ rawBody: body, headers: { "X-Hook-Signature": `t=${badTs},v1=${badSig}` }, secret, nowUnix: now }), false);
      }

      const tampered = body.slice(0, -2) + "9}";
      assert.equal(mod.verifyHookSignature({ rawBody: tampered, headers: good, secret, nowUnix: now }), false, `${slug} sync tamper`);
      assert.equal(await mod.verifyHookSignatureAsync({ rawBody: tampered, headers: good, secret, nowUnix: now }), false, `${slug} async tamper`);
      assert.equal(mod.verifyHookSignature({ rawBody: body, headers: good, secret, toleranceSec: 10, nowUnix: now + 60 }), false, `${slug} expired`);
    }

    // Path traversal segment validation on generated TS methods.
    const mapMod = await import(pathToFileURL(path.join(ROOT, "typescript", "packages", "maphook", "dist", "index.mjs")).href);
    const mc = new mapMod.MapHookClient({ apiKey: "demo_key", baseUrl });
    for (const badSeg of ["", ".", "..", "../routes/x", "a/b", "a\\b", "a?b", "a#b", "a\x00b"]) {
      await assert.rejects(() => mc.getV1DictionariesName({ name: badSeg }), TypeError);
    }
  } finally {
    await new Promise((resolve) => srv.close(resolve));
    await new Promise((resolve) => targetSrv.close(resolve));
  }
});

test("all Make.com blueprints and Zapier CLI apps are valid, safe, and secret-free", () => {
  const makeDir = path.join(ROOT, "connectors", "make");
  const bpFiles = fs.readdirSync(makeDir).filter((f) => f.endsWith(".json")).sort();
  assert.equal(bpFiles.length, SERVICES.length + 1, `expected ${SERVICES.length + 1} Make blueprints, got ${bpFiles.length}`);
  for (const f of bpFiles) {
    const raw = fs.readFileSync(path.join(makeDir, f), "utf8");
    const bp = JSON.parse(raw);
    assert.ok(typeof bp.name === "string" && bp.name.length > 0, `${f} missing name`);
    assert.ok(Array.isArray(bp.flow) && bp.flow.length > 0, `${f} missing flow`);
    assert.ok(bp.metadata && typeof bp.metadata === "object", `${f} missing metadata`);
    assert.ok(!raw.includes("api.record88.dev"), `${f} must not reference api.record88.dev`);
    for (const frag of FORBIDDEN_CONNECTOR_FRAGMENTS) {
      assert.ok(!raw.includes(frag), `${f} must not reference ${frag}`);
    }
    if (f === "00-webhook-pipeline-blueprint.json") {
      for (const step of bp.flow) {
        assert.ok(step.mapper.url.includes("/v1/in/"), `pipeline step must target /v1/in/: ${step.mapper.url}`);
      }
    }
  }

  for (const [slug] of SERVICES) {
    const zdir = path.join(ROOT, "connectors", "zapier", slug);
    const pkg = JSON.parse(fs.readFileSync(path.join(zdir, "package.json"), "utf8"));
    assert.equal(pkg.name, `zapier-${slug}`);
    const authCode = fs.readFileSync(path.join(zdir, "authentication.js"), "utf8");
    assert.ok(!authCode.includes("connectionLabel") || !authCode.match(/connectionLabel:.*authData\.apiKey/), `${slug} connectionLabel must not expose apiKey`);
    assert.ok(!authCode.includes("api.record88.dev"), `${slug} auth must not reference api.record88.dev`);
    if (SUITE_AUTH_SERVICES.has(slug)) {
      assert.ok(authCode.includes("/v1/suite/status"), `${slug} auth test must use /v1/suite/status`);
    } else if (slug === "zughook") {
      assert.ok(authCode.includes("/v1/tenant/me"), `${slug} auth test must use /v1/tenant/me`);
    } else {
      assert.ok(authCode.includes("/v1/usage"), `${slug} auth test must use /v1/usage`);
    }
    for (const rel of ["index.js", "authentication.js", "triggers/webhook.js"]) {
      const code = fs.readFileSync(path.join(zdir, rel), "utf8");
      new vm.Script(code, { filename: `${slug}/${rel}` });
    }
    const createsDir = path.join(zdir, "creates");
    const creates = fs.readdirSync(createsDir).filter((f) => f.endsWith(".js"));
    assert.ok(creates.length >= 1, `${slug} zapier missing creates`);
    for (const cf of creates) {
      const cCode = fs.readFileSync(path.join(createsDir, cf), "utf8");
      new vm.Script(cCode, { filename: `${slug}/creates/${cf}` });
      for (const frag of FORBIDDEN_CONNECTOR_FRAGMENTS) {
        assert.ok(!cCode.includes(frag), `${slug}/creates/${cf} must not reference ${frag}`);
      }
      assert.ok(!cCode.includes("api.record88.dev"), `${slug}/creates/${cf} must not reference api.record88.dev`);
    }
  }

  // Top 5 Zapier marketplace submission quality checks.
  const top5 = ["zughook", "x12hook", "record88", "spoolhook", "sievehook"];
  const trailingStop = new Set(["a", "an", "the", "and", "or", "for", "from", "to", "of", "in", "on", "with", "via", "into", "by", "as", "at"]);
  for (const slug of top5) {
    const createsDir = path.join(ROOT, "connectors", "zapier", slug, "creates");
    for (const cf of fs.readdirSync(createsDir).filter((f) => f.endsWith(".js"))) {
      const code = fs.readFileSync(path.join(createsDir, cf), "utf8");
      const labelMatch = code.match(/label:\s*"([^"]+)"/);
      assert.ok(labelMatch, `${slug}/${cf} missing display.label`);
      const label = labelMatch[1];
      assert.ok(label.length <= 50, `${slug}/${cf} label exceeds 50 chars: ${label}`);
      const lastWord = label.trim().split(/\s+/).pop().toLowerCase();
      assert.ok(!trailingStop.has(lastWord), `${slug}/${cf} label ends with dangling word "${lastWord}": ${label}`);
      assert.ok(!/noun:\s*"Request"/.test(code), `${slug}/${cf} should use a domain noun instead of generic Request`);
    }
  }
});
