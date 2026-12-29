export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class MapHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Service health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Update monthly overage spend cap and threshold alert webhook */
  postV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** Update monthly overage spend cap and threshold alert webhook */
  patchV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout session for Pro or Scale plans */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session for the authenticated tenant */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Deterministically infer a zero-float MapSpec JSON program from sample input and desired output JSON */
  postV1DemoInfer(options?: RequestOptions): Promise<any>;
  /** List Tier 2 shared crosswalk dictionaries and plan quota usage */
  getV1Dictionaries(options?: RequestOptions): Promise<any>;
  /** Retrieve decrypted Tier 2 shared crosswalk dictionary (Pro/Scale) */
  getV1DictionariesName(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Create or replace an AES-256-GCM encrypted Tier 2 shared crosswalk dictionary (Pro/Scale) */
  putV1DictionariesName(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Delete a Tier 2 shared crosswalk dictionary (Pro/Scale) */
  deleteV1DictionariesName(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Export Tier 2 crosswalk dictionary as RFC 4180 CSV (Pro/Scale) */
  getV1DictionariesNameCsv(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Bulk import/sync Tier 2 crosswalk dictionary from CSV (replace or merge mode, Pro/Scale) */
  postV1DictionariesNameCsv(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Perform single forward or reverse crosswalk dictionary lookup (Pro/Scale) */
  getV1DictionariesNameLookup(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Perform batch (1..250 keys) forward or reverse crosswalk lookup (Pro/Scale) */
  postV1DictionariesNameLookup(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Restore a prior immutable dictionary snapshot as a new monotonic version (Pro/Scale) */
  postV1DictionariesNameRollback(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** List immutable version snapshots for a Tier 2 crosswalk dictionary (Pro/Scale) */
  getV1DictionariesNameVersions(pathParams: { name: string }, options?: RequestOptions): Promise<any>;
  /** Zero-retention webhook ingest, split, transform, and primary/tee dispatch */
  postV1InRouteId(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Evaluate an output-shaped mapping program against sample JSON */
  postV1PlaygroundEvaluate(options?: RequestOptions): Promise<any>;
  /** List mapping routes and delivery telemetry */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create an output-shaped mapping, splitting, and routing endpoint */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Inspect route configuration and decrypted program */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Atomically update route program, policies, or secrets */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete route */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Dry-run a route against a sample payload and live Tier 2 shared dictionaries */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List push-only map_ SFTP inboxes for tenant (Pro/Scale) */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create push-only map_ SFTP inbox and trigger on-demand SFTP ingress (Pro/Scale) */
  postV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Inspect an SFTP inbox configuration */
  getV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update SFTP inbox default route, CIDRs, error webhook, or flags */
  patchV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP inbox */
  deleteV1SftpInboxesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Attach an SSH public key to an SFTP inbox */
  postV1SftpInboxesIdKeys(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Revoke an SSH public key from an SFTP inbox */
  deleteV1SftpInboxesIdKeysKeyId(pathParams: { id: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate or disable the fallback SFTP password token */
  postV1SftpInboxesIdRotatePassword(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List tenant Managed SFTP Pull sources and plan quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source bound to an inbox with default_route_id */
  postV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Probe and fetch SSH host-key fingerprints for Managed SFTP Pull pinning */
  postV1SftpPullSourcesProbeHostkey(options?: RequestOptions): Promise<any>;
  /** Inspect a Managed SFTP Pull source */
  getV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update mutable Managed SFTP Pull source settings */
  patchV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete a Managed SFTP Pull source */
  deleteV1SftpPullSourcesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause Managed SFTP Pull source */
  postV1SftpPullSourcesIdPause(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger immediate poll on Managed SFTP Pull source */
  postV1SftpPullSourcesIdPollNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote pending SSH key to active */
  postV1SftpPullSourcesIdPromoteKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate pending SSH key version for zero-downtime rotation */
  postV1SftpPullSourcesIdRotateKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89) */
  postV1SftpPush(options?: RequestOptions): Promise<any>;
  /** Provision a free Sandbox API key */
  postV1Signup(options?: RequestOptions): Promise<any>;
  /** Receive and verify signed Stripe subscription and checkout webhook events */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Inspect authenticated tenant and unified iso_suite_* bundle status */
  getV1SuiteStatus(options?: RequestOptions): Promise<any>;
  /** List curated ERP output mapping templates with optional erp/q filters */
  getV1Templates(options?: RequestOptions): Promise<any>;
  /** Retrieve a single curated ERP output mapping template */
  getV1TemplatesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Transform JSON synchronously using an inline MapSpec program or a saved route_id (bills 1 metered unit) */
  postV1Transform(options?: RequestOptions): Promise<any>;
}
