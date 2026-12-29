export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class LedesHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Issue free lds_test_ sandbox key (50 units/mo) */
  postV1AuthSandboxKey(options?: RequestOptions): Promise<any>;
  /** Deterministically repair delimiters, line numbers, IF/IE units, billing dates, and int64 rounding/totals */
  postV1Autofix(options?: RequestOptions): Promise<any>;
  /** Create a Stripe checkout session for Metered Pro or Platform / OEM */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Redirect to the Stripe customer billing portal */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Create a Stripe customer billing portal session URL */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Compile CSV or JSON invoices into validated LEDES 1998B / 98BI with UTBMS & exact int64 math checks */
  postV1Compile(options?: RequestOptions): Promise<any>;
  /** Lossless cross-dialect LEDES conversion (with optional JSON currency/tax overlay) */
  postV1Convert(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 48 KiB demo LEDES auto-repair (0 billed units) */
  postV1DemoAutofix(options?: RequestOptions): Promise<any>;
  /** Unauthenticated CSV/JSON -> LEDES 1998B / 98BI demo compiler (48 KiB / 500 lines max, 20 req/min) */
  postV1DemoCompile(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 48 KiB demo pre-flight inspector (0 billed units) */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 64 KiB demo OCG ruleset + portal profile evaluator (0 billed units) */
  postV1DemoOcgEvaluate(options?: RequestOptions): Promise<any>;
  /** Serialize ledeshook.invoice/v1 JSON into deterministic 1998B, 98BI V2, or XML 2.1 */
  postV1Generate(options?: RequestOptions): Promise<any>;
  /** List custom Outside Counsel Guidelines (OCG) rulesets for tenant (paid plans) */
  getV1OcgRulesets(options?: RequestOptions): Promise<any>;
  /** Create a custom Outside Counsel Guidelines (OCG) ruleset (paid plans) */
  postV1OcgRulesets(options?: RequestOptions): Promise<any>;
  /** Get a custom OCG ruleset */
  getV1OcgRulesetsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Replace/update a custom OCG ruleset */
  putV1OcgRulesetsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete a custom OCG ruleset */
  deleteV1OcgRulesetsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Parse LEDES 1998B / 98BI V2 / XML 2.0/2.1 into ledeshook.invoice/v1 JSON + portal diagnostics */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** List @in.ledeshook.dev SMTP-to-webhook routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create @in.ledeshook.dev SMTP-to-webhook route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get an SMTP-to-webhook route */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an SMTP-to-webhook route */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SMTP-to-webhook route */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a synthetic test webhook delivery for a route */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List zero-disk sftp.ledeshook.dev push-only SFTP inboxes */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create sftp.ledeshook.dev push-only SFTP inbox (lds_<slug>) */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Get an SFTP inbox */
  getV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an SFTP inbox */
  patchV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP inbox */
  deleteV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Add an SSH public key to an SFTP inbox */
  postV1SftpInboxesIdKeys(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Remove an SSH public key from an SFTP inbox */
  deleteV1SftpInboxesIdKeysKeyId(pathParams: { id: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate or re-enable SFTP inbox password */
  postV1SftpInboxesIdRotatePassword(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List Managed SFTP Pull sources and quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source backed by Cloud KMS SSH keys */
  postV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Probe SSH host-key fingerprints for Managed SFTP Pull pinning */
  postV1SftpPullSourcesProbeHostkey(options?: RequestOptions): Promise<any>;
  /** Inspect Managed SFTP Pull source */
  getV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update Managed SFTP Pull source */
  patchV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete Managed SFTP Pull source */
  deleteV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause Managed SFTP Pull source */
  postV1SftpPullSourcesIdPause(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger immediate poll */
  postV1SftpPullSourcesIdPollNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote pending SSH key to active */
  postV1SftpPullSourcesIdPromoteKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate pending SSH key for rotation */
  postV1SftpPullSourcesIdRotateKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe billing webhook events */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Get live monthly unit usage and hard spend cap */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Update hard monthly spend cap in cents */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
  /** Run portal pre-flight conformance and math checks without echoing narratives */
  postV1Validate(options?: RequestOptions): Promise<any>;
}
