export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class X12HookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Synthesize standalone 997 or 999 Functional Acknowledgment (0 billable units) */
  postV1Ack(options?: RequestOptions): Promise<any>;
  /** Rotate the authenticated tenant's API key and revoke prior keys */
  postV1AuthRotateKey(options?: RequestOptions): Promise<any>;
  /** Request a free 100-set/mo sandbox API key */
  postV1AuthSandboxKey(options?: RequestOptions): Promise<any>;
  /** Redirect to a Stripe Checkout Session (?plan=metered_pro|platform_oem&interval=monthly|annual) or return JSON */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout Session for Metered Pro ($39/mo or $390/yr) or Platform / OEM ($199/mo or $1,990/yr) */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session (returns JSON or 303 redirect when ?redirect=true) */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session for the authenticated tenant */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Send a Stripe Billing Portal recovery link to an active paid account email (anti-enumeration) */
  postV1BillingPortalEmail(options?: RequestOptions): Promise<any>;
  /** List self-serve trading partner certification links */
  getV1Certifications(options?: RequestOptions): Promise<any>;
  /** Create a time-limited self-serve trading partner certification link (/s/cert_<token>) */
  postV1Certifications(options?: RequestOptions): Promise<any>;
  /** Revoke a trading partner certification link immediately */
  deleteV1CertificationsCertId(pathParams: { certId: string }, options?: RequestOptions): Promise<any>;
  /** Unauthenticated loopback inspector (32 KB max, 20 req/min/IP, 0 units) */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** Unauthenticated sandbox generator for 4x6 GS1-128 ZPL/PDF shipping labels (0 units billed) */
  postV1DemoLabels(options?: RequestOptions): Promise<any>;
  /** Generate deterministic raw X12 from canonical JSON */
  postV1Generate(options?: RequestOptions): Promise<any>;
  /** Generate 4x6 GS1-128 / UCC-128 ZPL or pure-Go PDF shipping labels from an X12 856 ASN */
  postV1Labels(options?: RequestOptions): Promise<any>;
  /** Parse raw X12 interchange into domain-normalized JSON + optional 997/999 Ack */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List push-only SFTP intake inboxes for the authenticated paid tenant */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create a push-only SFTP intake inbox (x12_<slug>) on sftp.x12hook.dev */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Get a single SFTP intake inbox */
  getV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update webhook URL, error_webhook_url, ack_mode (997/999), strict mode, allowed_cidrs, or disabled state */
  patchV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP intake inbox and release its x12_<slug> username */
  deleteV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Attach an authorized SSH public key (Ed25519, ECDSA P-256/384/521, or RSA >= 2048) */
  postV1SftpInboxesIdKeys(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Revoke and delete an SSH public key from an SFTP inbox */
  deleteV1SftpInboxesIdKeysKeyId(pathParams: { id: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate the SFTP inbox password and invalidate prior password sessions */
  postV1SftpInboxesIdRotatePassword(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List tenant Managed SFTP Pull sources and KMS/HSM quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source backed by Cloud KMS or FIPS 140-2 L3 HSM */
  postV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Probe and fetch SSH host-key fingerprints for Managed SFTP Pull pinning */
  postV1SftpPullSourcesProbeHostkey(options?: RequestOptions): Promise<any>;
  /** Inspect Managed SFTP Pull source and recent poll runs */
  getV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update mutable Managed SFTP Pull source settings */
  patchV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete Managed SFTP Pull source and schedule Cloud KMS key destruction */
  deleteV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause or resume polling for a Managed SFTP Pull source */
  postV1SftpPullSourcesIdPause(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger an immediate on-demand poll for a Managed SFTP Pull source */
  postV1SftpPullSourcesIdPollNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote the pending rotated SSH key version to primary */
  postV1SftpPullSourcesIdPromoteKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate a pending SSH key version for zero-downtime key rotation */
  postV1SftpPullSourcesIdRotateKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89) */
  postV1SftpPush(options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe billing and subscription webhook events */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Return live period usage, hard spend cap, and estimated monthly invoice */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Update hard_spend_cap_cents (min 3900 for metered_pro, 19900 for platform_oem, 0 for edi_suite, or null) and alert_webhook_url */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
}
