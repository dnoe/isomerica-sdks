export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class ZugHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Liveness and KoSIT sidecar health status */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Request a one-time portal login magic link via email */
  postV1AuthMagicLink(options?: RequestOptions): Promise<any>;
  /** Render the CSRF-safe magic-link sign-in confirmation page */
  getV1AuthVerify(options?: RequestOptions): Promise<any>;
  /** Consume a magic-link token and issue an HttpOnly zh_session cookie */
  postV1AuthVerify(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Checkout for a paid plan */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout URL (JSON) or redirect (form POST) */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Redirect to the Stripe Customer Billing Portal */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Customer Billing Portal URL (JSON) or redirect (form POST) */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Receive ZugHook Stripe subscription and billing lifecycle webhooks */
  postV1BillingStripeWebhook(options?: RequestOptions): Promise<any>;
  /** Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0 for an authenticated tenant */
  postV1ExportDatev(options?: RequestOptions): Promise<any>;
  /** Ingest signed Stripe invoice or credit note webhook events for a tenant endpoint */
  postV1HooksStripeEndpointId(pathParams: { endpointId: string }, options?: RequestOptions): Promise<any>;
  /** Ingest signed non-Stripe billing webhooks (paddle, chargebee, shopify, xero, quickbooks) for a tenant endpoint */
  postV1HooksProviderEndpointId(pathParams: { provider: string; endpointId: string }, options?: RequestOptions): Promise<any>;
  /** Extract embedded XML (if PDF/A-3) and parse CII/UBL into canonical zughook.invoice/v1 int64 JSON with optional webhook forwarding */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** List supported e-invoice profiles (EN16931, XRechnung 3.0.2, ZUGFeRD 2.5.2, Factur-X 1.09) */
  getV1Profiles(options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** Render ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML from a Stripe invoice payload */
  postV1Render(options?: RequestOptions): Promise<any>;
  /** Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0 in sandbox mode */
  postV1SandboxDatev(options?: RequestOptions): Promise<any>;
  /** Inspect tax-inclusive rounding and EN16931 field mapping in sandbox mode */
  postV1SandboxDiff(options?: RequestOptions): Promise<any>;
  /** Render a watermarked Sandbox ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML preview */
  postV1SandboxRender(options?: RequestOptions): Promise<any>;
  /** Validate ZUGFeRD PDF/A-3 or XRechnung/Factur-X XML in sandbox mode (max 4 MiB, rate-limited by IP) */
  postV1SandboxValidate(options?: RequestOptions): Promise<any>;
  /** List paid-tier push-only SFTP intake inboxes (sftp.zughook.dev) */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create a push-only SFTP intake inbox (zug_*) */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Get a push-only SFTP intake inbox */
  getV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Update a push-only SFTP intake inbox */
  patchV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a push-only SFTP intake inbox */
  deleteV1SftpInboxesInboxId(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Add an SSH public key to a push-only SFTP inbox */
  postV1SftpInboxesInboxIdKeys(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** Remove an SSH public key from a push-only SFTP inbox */
  deleteV1SftpInboxesInboxIdKeysKeyId(pathParams: { inboxId: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate the password credential for a push-only SFTP inbox */
  postV1SftpInboxesInboxIdRotatePassword(pathParams: { inboxId: string }, options?: RequestOptions): Promise<any>;
  /** List Managed SFTP Pull sources and active plan quotas (static egress 136.108.205.89) */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source and mint Cloud KMS/HSM client keypair */
  postV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Probe an external SFTP server for its SSH public host keys before creating a Managed SFTP Pull source */
  postV1SftpPullSourcesProbeHostkey(options?: RequestOptions): Promise<any>;
  /** Get a Managed SFTP Pull source */
  getV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Update or pause/resume a Managed SFTP Pull source */
  patchV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a Managed SFTP Pull source and revoke its KMS/HSM key */
  deleteV1SftpPullSourcesSourceId(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Pause scheduled polling for a Managed SFTP Pull source */
  postV1SftpPullSourcesSourceIdPause(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Trigger an immediate out-of-band poll run for a Managed SFTP Pull source */
  postV1SftpPullSourcesSourceIdPollNow(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Promote the pending rotated SSH key to active for a Managed SFTP Pull source */
  postV1SftpPullSourcesSourceIdPromoteKey(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Generate a zero-downtime next SSH keypair for a Managed SFTP Pull source */
  postV1SftpPullSourcesSourceIdRotateKey(pathParams: { sourceId: string }, options?: RequestOptions): Promise<any>;
  /** Deliver an outbound e-invoice file via Managed SFTP Push (static egress IPv4 136.108.205.89) */
  postV1SftpPush(options?: RequestOptions): Promise<any>;
  /** List recent invoice and credit-note conversion records for the tenant */
  getV1TenantInvoices(options?: RequestOptions): Promise<any>;
  /** Replay a rejected or delivery-failed Stripe invoice or credit note */
  postV1TenantInvoicesStripeInvoiceIdReplay(pathParams: { stripeInvoiceId: string }, options?: RequestOptions): Promise<any>;
  /** Generate a new tenant API key */
  postV1TenantKeys(options?: RequestOptions): Promise<any>;
  /** Revoke an API key by its SHA-256 key hash */
  deleteV1TenantKeysKeyHash(pathParams: { keyHash: string }, options?: RequestOptions): Promise<any>;
  /** Fetch authenticated tenant profile, billing usage, API keys, and webhook endpoints */
  getV1TenantMe(options?: RequestOptions): Promise<any>;
  /** Update seller profile, delivery configuration, default compliance profile, and Stripe key */
  postV1TenantProfile(options?: RequestOptions): Promise<any>;
  /** Register a Stripe webhook ingestion endpoint for the tenant */
  postV1TenantWebhookEndpoints(options?: RequestOptions): Promise<any>;
  /** Delete a registered Stripe webhook ingestion endpoint */
  deleteV1TenantWebhookEndpointsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Validate inbound ZUGFeRD PDF/A-3 or XRechnung UBL/CII XML via KoSIT 1.6.3 and Mustang PDF/A-3 */
  postV1Validate(options?: RequestOptions): Promise<any>;
  /** Verify an EN16931 / XRechnung / Factur-X XML document */
  postV1Verify(options?: RequestOptions): Promise<any>;
}
