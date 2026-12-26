export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class Record88Client {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Liveness probe */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** List or search standard NACHA ACH return reason codes (R01-R85) */
  getV1AchReturnCodes(options?: RequestOptions): Promise<any>;
  /** Look up a NACHA ACH return reason code (e.g., R01) */
  getV1AchReturnCodesCode(pathParams: { code: string }, options?: RequestOptions): Promise<any>;
  /** List all standard 3-digit BAI2 type codes */
  getV1Baicodes(options?: RequestOptions): Promise<any>;
  /** Look up a 3-digit BAI2 type code */
  getV1BaicodesCode(pathParams: { code: string }, options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Checkout for a tier and billing interval (or list plans when tier omitted) */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout Session URL for Starter, Treasury, or Platform (monthly or annual) */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session for an active subscription key */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Compile and self-audit an outbound ISO 20022 pain.001, Bank Positive Pay, or NACHA ACH wire file */
  postV1Compile(options?: RequestOptions): Promise<any>;
  /** List supported pain.001, Positive Pay, and NACHA dialect profiles and field constraints */
  getV1CompileProfiles(options?: RequestOptions): Promise<any>;
  /** List or search ISO 20022 status and ExternalStatusReason1Code reject codes */
  getV1Isocodes(options?: RequestOptions): Promise<any>;
  /** Look up an ISO 20022 payment/group status or ExternalStatusReason1Code reject code */
  getV1IsocodesCode(pathParams: { code: string }, options?: RequestOptions): Promise<any>;
  /** Initiate two-step self-serve lost API key recovery by subscriber email */
  postV1KeysRecover(options?: RequestOptions): Promise<any>;
  /** Confirm lost API key recovery token and rotate active keys */
  postV1KeysRecoverConfirm(options?: RequestOptions): Promise<any>;
  /** Rotate active API key */
  postV1KeysRotate(options?: RequestOptions): Promise<any>;
  /** Issue a free 256 KiB Sandbox test API key (r88_test_...) */
  postV1KeysSandbox(options?: RequestOptions): Promise<any>;
  /** Structural & checksum audit without transaction normalization (BAI2, MT940, camt.052, camt.053, camt.054, pain.002, NACHA, pain.001) */
  postV1Lint(options?: RequestOptions): Promise<any>;
  /** Parse and reconcile an inbound financial statement */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** Reconcile outbound pain.001 or NACHA payments against inbound pain.002, camt.054, or NACHA 799 returns */
  postV1ReconcileReturns(options?: RequestOptions): Promise<any>;
  /** Checksum- & Mod-97-preserving deterministic PII redaction */
  postV1Redact(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 64 KiB sandbox payment & Positive Pay compiler (max 25 items) */
  postV1SandboxCompile(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 64 KiB sandbox statement parser */
  postV1SandboxParse(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 64 KiB sandbox return reconciliation */
  postV1SandboxReconcileReturns(options?: RequestOptions): Promise<any>;
  /** List tenant push-only SFTP inboxes (r88_<slug>) */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create a push-only SFTP inbox on sftp.record88.dev:22 with optional HMAC webhook delivery */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Get details for a single SFTP inbox */
  getV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Update SFTP inbox CIDR allowlist, webhook URL/secret, or validation flags */
  patchV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP inbox immediately revoking active sessions */
  deleteV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Attach an SSH public key (max 5 per inbox) */
  postV1SftpInboxesInboxIdKeys(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Revoke an SSH public key immediately */
  deleteV1SftpInboxesInboxIdKeysKeyId(pathParams: { inboxId: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate or disable the high-entropy sftpsec_ fallback password */
  postV1SftpInboxesInboxIdRotatePassword(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** List tenant Managed SFTP Pull sources and active KMS/HSM quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source backed by a non-extractable Cloud KMS or HSM key */
  postV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Probe and fetch SSH host-key SHA-256 fingerprints before creating a pull source */
  postV1SftpPullSourcesProbeHostkey(options?: RequestOptions): Promise<any>;
  /** Inspect Managed SFTP Pull source status and recent poll runs */
  getV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Update mutable pull source settings or re-enable after billing/key updates */
  patchV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Delete pull source and schedule Cloud KMS key destruction */
  deleteV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Pause scheduled polling on a Managed SFTP Pull source */
  postV1SftpPullSourcesSourceIdPause(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Trigger an immediate bounded poll tick (rate-limited 1/min per source) */
  postV1SftpPullSourcesSourceIdPollNow(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Test pending KMS key via live SSH auth and promote it on success */
  postV1SftpPullSourcesSourceIdPromoteKey(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Create a pending dual-key KMS version for zero-downtime key rotation or SOFTWARE/HSM migration */
  postV1SftpPullSourcesSourceIdRotateKey(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89) */
  postV1SftpPush(options?: RequestOptions): Promise<any>;
  /** Inspect active API key tier, unified monthly quota usage, and parse/compile counters */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Configure hard monthly spend cap (cents) for the active API key */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
}
