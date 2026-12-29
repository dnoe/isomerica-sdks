export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class CargoHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Service health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Public read-only IATA ONE Record JSON-LD LogisticsObject dereference endpoint */
  getOneRecordLogisticsObjectsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Run EU ICS2 Release 3 and US ACAS CBP 7+1 pre-loading security readiness audit */
  postV1Audit(options?: RequestOptions): Promise<any>;
  /** 302 redirect to Stripe Checkout for ?plan=starter|production|scale&interval=monthly|annual */
  getV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create dynamic Stripe Checkout session for starter, production, or scale (monthly or annual) */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create customer-scoped Stripe Billing Portal session using Bearer API key */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Convert between Cargo-IMP, Cargo-XML (XFWB/XFHL/XFSU), ONE Record JSON-LD, and Domain JSON */
  postV1Convert(options?: RequestOptions): Promise<any>;
  /** Public IATA AWB Mod-7 check-digit validator */
  postV1DemoAwb(options?: RequestOptions): Promise<any>;
  /** Public Cargo-IMP / Type B sandbox inspector (32 KiB max) */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** Public monthly CargoHook vs legacy VAN pricing calculator */
  postV1DemoPricing(options?: RequestOptions): Promise<any>;
  /** Check IATA SHC codes or raw FWB/FFM for DGR segregation & lithium-battery warnings (unauthenticated demo) */
  postV1DemoShcCheck(options?: RequestOptions): Promise<any>;
  /** Stitch demo presets or mixed Cargo-IMP/Cargo-XML payloads into AWB timelines (unauthenticated demo) */
  postV1DemoTimelineStitch(options?: RequestOptions): Promise<any>;
  /** Generate 69-char wrapped Cargo-IMP from Canonical JSON */
  postV1Generate(options?: RequestOptions): Promise<any>;
  /** List tenant-hosted read-only IATA ONE Record JSON-LD objects (paid plans) */
  getV1OneRecordObjects(options?: RequestOptions): Promise<any>;
  /** Publish Cargo-IMP, Cargo-XML, or ONE Record JSON-LD to a hosted read-only /one-record/logistics-objects/{id} endpoint (paid plans) */
  postV1OneRecordObjects(options?: RequestOptions): Promise<any>;
  /** Inspect a tenant-hosted ONE Record object (paid plans) */
  getV1OneRecordObjectsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Revoke and delete a hosted ONE Record object (paid plans) */
  deleteV1OneRecordObjectsId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Parse Cargo-IMP (FWB, FHL, FSU, FFM, FFR, MVT, LDM, FNA, FMA) or inbound Cargo-XML (XFWB, XFHL, XFZB, XFSU) to Domain JSON */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** List inbound SMTP-to-webhook routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create an @in.cargohook.dev SMTP-to-webhook route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get an inbound SMTP-to-webhook route */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an inbound SMTP-to-webhook route */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an inbound SMTP-to-webhook route */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a signed test webhook delivery for an inbound route */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Issue a free Sandbox API key (250 units/mo) */
  postV1SandboxKey(options?: RequestOptions): Promise<any>;
  /** List zero-disk sftp.cargohook.dev push-only SFTP inboxes */
  getV1SftpInboxes(options?: RequestOptions): Promise<any>;
  /** Create sftp.cargohook.dev push-only SFTP inbox (crg_<slug>, 10 MiB) */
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
  /** Rotate or enable SFTP inbox password */
  postV1SftpInboxesIdRotatePassword(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List tenant Managed SFTP Pull sources and quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source backed by Cloud KMS SSH keys */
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
  /** Check IATA SHC codes or raw FWB/FFM for DGR segregation & lithium-battery warnings (authenticated, 1 unit) */
  postV1ShcCheck(options?: RequestOptions): Promise<any>;
  /** List persisted stateful AWB timelines for the authenticated tenant */
  getV1Timelines(options?: RequestOptions): Promise<any>;
  /** Stitch mixed Cargo-IMP and Cargo-XML messages into deduplicated AWB milestone timelines */
  postV1TimelinesStitch(options?: RequestOptions): Promise<any>;
  /** Fetch a persisted stateful AWB milestone timeline */
  getV1TimelinesAwb(pathParams: { awb: string }, options?: RequestOptions): Promise<any>;
  /** Delete a persisted stateful AWB milestone timeline */
  deleteV1TimelinesAwb(pathParams: { awb: string }, options?: RequestOptions): Promise<any>;
  /** Get current billing period usage and spend cap */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Set hard monthly spend cap in USD cents */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe subscription & invoice lifecycle webhooks */
  postV1WebhooksStripe(options?: RequestOptions): Promise<any>;
}
