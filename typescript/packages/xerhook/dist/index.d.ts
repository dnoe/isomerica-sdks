export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class XerHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Provision a free Sandbox API key for an email address */
  createSandboxKey(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout session and return a session URL (JSON) or redirect (form) */
  createBillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session for the authenticated tenant */
  createBillingPortal(options?: RequestOptions): Promise<any>;
  /** Convert between .xer, MSPDI .xml, and Domain JSON */
  convertSchedule(options?: RequestOptions): Promise<any>;
  /** Unauthenticated sandbox baseline vs. update schedule diff */
  demoDiff(options?: RequestOptions): Promise<any>;
  /** Unauthenticated 64 KiB sandbox schedule parser and DCMA inspector */
  demoInspect(options?: RequestOptions): Promise<any>;
  /** Unauthenticated sandbox executive DCMA 14-Point & TIA PDF report generator */
  demoReportPdf(options?: RequestOptions): Promise<any>;
  /** Unauthenticated sandbox .xer sanitizer (strip POBS/RISKTYPE bloat and repair CP1252) */
  demoSanitizeXer(options?: RequestOptions): Promise<any>;
  /** Compare baseline vs. update schedules into xerhook.diff/v1 JSON */
  diffSchedules(options?: RequestOptions): Promise<any>;
  /** Generate clean .xer or MSPDI .xml from Domain JSON */
  generateSchedule(options?: RequestOptions): Promise<any>;
  /** Parse .xer or MSPDI .xml to xerhook.schedule/v1 JSON */
  parseSchedule(options?: RequestOptions): Promise<any>;
  /** Generate an executive DCMA 14-Point & TIA Delay PDF 1.4 report */
  generateReportPdf(options?: RequestOptions): Promise<any>;
  /** List @in.xerhook.dev SMTP routes */
  listRoutes(options?: RequestOptions): Promise<any>;
  /** Create @in.xerhook.dev SMTP route */
  createRoute(options?: RequestOptions): Promise<any>;
  /** Get an @in.xerhook.dev SMTP route */
  getRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an @in.xerhook.dev SMTP route */
  updateRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an @in.xerhook.dev SMTP route */
  deleteRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a signed xer.route.test webhook delivery to a route */
  testRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Strip %T POBS bloat and repair CP1252 mojibake in a Primavera P6 .xer file */
  sanitizeXer(options?: RequestOptions): Promise<any>;
  /** List zero-disk sftp.xerhook.dev push-only SFTP inboxes */
  listSftpinboxes(options?: RequestOptions): Promise<any>;
  /** Create sftp.xerhook.dev push-only SFTP inbox (xer_<slug>, 24 MiB) */
  createSftpinbox(options?: RequestOptions): Promise<any>;
  /** Get an SFTP inbox */
  getSftpinbox(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update an SFTP inbox */
  updateSftpinbox(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete an SFTP inbox */
  deleteSftpinbox(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Add an SSH public key to an SFTP inbox */
  addSftpinboxKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Remove an SSH public key from an SFTP inbox */
  deleteSftpinboxKey(pathParams: { id: string; keyId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate or enable SFTP inbox password */
  rotateSftpinboxPassword(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List Managed SFTP Pull sources and quotas */
  listSftppullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source backed by Cloud KMS SSH keys */
  createSftppullSource(options?: RequestOptions): Promise<any>;
  /** Probe SSH host-key fingerprints for Managed SFTP Pull pinning */
  probeSftppullHostKey(options?: RequestOptions): Promise<any>;
  /** Inspect Managed SFTP Pull source */
  getSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update Managed SFTP Pull source */
  updateSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete Managed SFTP Pull source */
  deleteSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause Managed SFTP Pull source */
  pauseSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger immediate poll on Managed SFTP Pull source */
  pollNowSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote pending SSH key to active */
  promoteSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate pending SSH key for rotation */
  rotateSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List read-only TIA and schedule diff share links */
  listShares(options?: RequestOptions): Promise<any>;
  /** Create a time-limited, revocable read-only TIA / schedule diff share packet */
  createShare(options?: RequestOptions): Promise<any>;
  /** Revoke a read-only TIA / schedule diff share link */
  revokeShare(pathParams: { shareId: string }, options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe billing webhook events */
  handleStripeWebhook(options?: RequestOptions): Promise<any>;
  /** Get current billing period usage and cap */
  getUsage(options?: RequestOptions): Promise<any>;
  /** Update monthly hard spend cap and spend alert webhook URL */
  updateUsageCap(options?: RequestOptions): Promise<any>;
  /** Run DCMA 14-Point and USACE/DOT conformance diagnostics without task arrays */
  validateSchedule(options?: RequestOptions): Promise<any>;
}
