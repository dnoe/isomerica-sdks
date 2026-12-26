export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class AS2HookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Receive RFC 4130 AS2 message and return synchronous/asynchronous signed MDN */
  postAs2StationId(pathParams: { stationId: string }, options?: RequestOptions): Promise<any>;
  /** Receive asynchronous RFC 4130 MDN callback for an outbound AS2 transmission */
  postAs2StationIdMdn(pathParams: { stationId: string }, options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Request email magic-link login for tenant portal */
  postV1AuthMagicLink(options?: RequestOptions): Promise<any>;
  /** Render magic-link confirmation form without consuming token */
  getV1AuthVerify(options?: RequestOptions): Promise<any>;
  /** Consume magic-link token and establish portal session cookie */
  postV1AuthVerify(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Checkout session for the selected plan */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout redirect from JSON or query parameters */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Redirect authenticated tenant to Stripe Billing Portal */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Process signed Stripe webhook events */
  postV1BillingStripeWebhook(options?: RequestOptions): Promise<any>;
  /** Allocate ephemeral 2-hour LOOP-* diagnostic station (CLI / v1 format) */
  postV1LoopbackSessions(options?: RequestOptions): Promise<any>;
  /** List read-only AS2 loopback conformance share links */
  getV1LoopbackShares(options?: RequestOptions): Promise<any>;
  /** Create a time-limited, revocable read-only AS2 loopback conformance report */
  postV1LoopbackShares(options?: RequestOptions): Promise<any>;
  /** Revoke a read-only loopback conformance share link */
  deleteV1LoopbackSharesShareId(pathParams: { shareId: string }, options?: RequestOptions): Promise<any>;
  /** Inspect ephemeral loopback session and diagnostic events */
  getV1LoopbackId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Download ephemeral loopback station X.509 certificate in PEM format */
  getV1LoopbackIdCertPem(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Stream loopback diagnostic events over Server-Sent Events */
  getV1LoopbackIdEvents(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger loopback preset self-test */
  postV1LoopbackIdSelftest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Download .tar.zst WORM audit archive */
  getV1MessagesDedupIdBundle(pathParams: { dedupId: string }, options?: RequestOptions): Promise<any>;
  /** Download raw decrypted payload for >512 KiB webhooks */
  getV1MessagesDedupIdPayload(pathParams: { dedupId: string }, options?: RequestOptions): Promise<any>;
  /** Replay webhook from GCS audit bundle (Growth & Compliance plans) */
  postV1MessagesDedupIdReplay(pathParams: { dedupId: string }, options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List stations */
  getV1Stations(options?: RequestOptions): Promise<any>;
  /** Create AS2 station with KMS-wrapped RSA-2048 key */
  postV1Stations(options?: RequestOptions): Promise<any>;
  /** Get station details and inbound AS2 URL */
  getV1StationsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update station webhook or X12 settings */
  patchV1StationsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an AS2 station */
  deleteV1StationsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List partner self-serve certificate exchange invites for a station */
  getV1StationsIdCertExchange(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Create a time-limited partner self-serve certificate exchange invite link */
  postV1StationsIdCertExchange(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Revoke a partner self-serve certificate exchange invite immediately */
  deleteV1StationsIdCertExchangeInviteId(pathParams: { id: string; inviteId: string }, options?: RequestOptions): Promise<any>;
  /** Download station public X.509 certificate in PEM format */
  getV1StationsIdCertPem(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List recent inbound and outbound AS2 messages for a station */
  getV1StationsIdMessages(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List station partners */
  getV1StationsIdPartners(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Register trading partner (enforces 3 Starter / 10 Growth / 30 Compliance cap) */
  postV1StationsIdPartners(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update trading partner certificates, URLs, or AS2 crypto settings */
  patchV1StationsIdPartnersPartnerId(pathParams: { id: string; partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a trading partner */
  deleteV1StationsIdPartnersPartnerId(pathParams: { id: string; partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate station X.509 cert keeping previous key in secondary overlap slot */
  postV1StationsIdRotateCert(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Clear secondary certificate overlap slot on a station */
  deleteV1StationsIdSecondaryCert(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send encrypted, signed, Zlib-compressed outbound AS2 message */
  postV1StationsIdSend(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Get AS2 <-> SFTP bridge configuration for a station (Growth / Compliance) */
  getV1StationsIdSftpBridge(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Create or update AS2 <-> SFTP bridge configuration (Growth / Compliance) */
  putV1StationsIdSftpBridge(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete station AS2 <-> SFTP bridge configuration */
  deleteV1StationsIdSftpBridge(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List inbound AS2 payloads ready for SFTP bridge delivery */
  getV1StationsIdSftpBridgeManifest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Download .tar.zst non-repudiation audit bundle using station X-Bridge-Token or portal/API auth */
  getV1StationsIdSftpBridgeMessagesDedupIdBundle(pathParams: { id: string; dedupId: string }, options?: RequestOptions): Promise<any>;
  /** Download decrypted inbound payload using station X-Bridge-Token or portal/API auth */
  getV1StationsIdSftpBridgeMessagesDedupIdPayload(pathParams: { id: string; dedupId: string }, options?: RequestOptions): Promise<any>;
  /** Bridge an outbound SFTP file payload to an AS2 trading partner */
  postV1StationsIdSftpBridgeOutboundEnqueue(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List station and partner certificate expiry alerts */
  getV1TenantCertAlerts(options?: RequestOptions): Promise<any>;
  /** Evaluate dual-certificate zero-downtime rollover readiness across stations and partners */
  getV1TenantCertRollover(options?: RequestOptions): Promise<any>;
  /** Create tenant Bearer API key */
  postV1TenantKeys(options?: RequestOptions): Promise<any>;
  /** Revoke a tenant Bearer API key */
  deleteV1TenantKeysKeyHash(pathParams: { keyHash: string }, options?: RequestOptions): Promise<any>;
  /** Inspect tenant quotas, overage counters, and stations */
  getV1TenantMe(options?: RequestOptions): Promise<any>;
  /** Inspect monthly AS2 usage, estimated overage, and hard spend cap */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Set or clear monthly hard overage spend cap in USD cents (0 clears) */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
}
