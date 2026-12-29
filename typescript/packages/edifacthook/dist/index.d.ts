export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class EdifactHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Synthesize standalone CONTRL or APERAK acknowledgment (0 billable units) */
  postV1Ack(options?: RequestOptions): Promise<any>;
  /** Issue free 100-unit/mo sandbox API key */
  postV1AuthSandboxKey(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Checkout Session (?plan=metered_pro|platform_oem&interval=monthly|annual) */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout Session for Metered Pro ($39/mo or $390/yr) or Platform / OEM ($199/mo or $1,990/yr) */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Billing Portal session */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Create Stripe Billing Portal session */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Unauthenticated bidirectional JSON -> UN/EDIFACT compiler (32 KB max, 20 req/min/IP, 0 units) */
  postV1DemoGenerate(options?: RequestOptions): Promise<any>;
  /** Unauthenticated Loopback Inspector (32 KB max, 20 req/min/IP, 0 units) */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** Serialize canonical Domain JSON to deterministic raw UN/EDIFACT */
  postV1Generate(options?: RequestOptions): Promise<any>;
  /** Parse raw UN/EDIFACT into domain JSON (or DCSA JSON) + optional CONTRL/APERAK Ack */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List @in.edifacthook.dev SMTP-to-webhook routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create an SSRF-validated @in.edifacthook.dev SMTP-to-webhook route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get a single SMTP-to-webhook route */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an SMTP-to-webhook route */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SMTP-to-webhook route */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a signed test webhook event to a route's webhook_url */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List push-only SFTP intake inboxes for the authenticated paid tenant */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create a push-only SFTP intake inbox (edif_<slug>) on sftp.edifacthook.dev */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Get a single SFTP intake inbox */
  getV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update webhook_url, error_webhook_url, output_format (domain|dcsa), ack_mode (contrl|aperak), allowed_cidrs, or disabled state */
  patchV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP intake inbox and release its edif_<slug> username */
  deleteV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Attach an authorized SSH public key to an SFTP inbox */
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
  /** Inspect Managed SFTP Pull source */
  getV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update mutable Managed SFTP Pull source settings */
  patchV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete Managed SFTP Pull source */
  deleteV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause Managed SFTP Pull source */
  postV1SftpPullSourcesIdPause(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger immediate poll on Managed SFTP Pull source */
  postV1SftpPullSourcesIdPollNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote pending SSH key to active */
  postV1SftpPullSourcesIdPromoteKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate pending SSH key version for zero-downtime rotation */
  postV1SftpPullSourcesIdRotateKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Deliver an outbound UN/EDIFACT file via Managed SFTP Push (static egress IPv4 136.108.205.89) */
  postV1SftpPush(options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe billing webhook events */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Live period usage, spend cap, and estimated accrued invoice */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Update hard_spend_cap_cents (min 3900 for metered_pro, 19900 for platform_oem, 0 for edi_suite, or null) and alert_webhook_url */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
}
