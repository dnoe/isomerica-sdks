export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class RailHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Decode 128-bit (32 hex) AAR S-918 passive RFID tag via query parameter */
  decodeAeitagGet(options?: RequestOptions): Promise<any>;
  /** Decode 128-bit (32 hex) AAR S-918 passive RFID tag via body */
  decodeAeitagPost(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Checkout session (gated by lab.isomerica.net) */
  createCheckoutSessionGet(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout session (gated by lab.isomerica.net) */
  createCheckoutSession(options?: RequestOptions): Promise<any>;
  /** Redirect to Stripe Customer Portal session */
  createBillingPortalSessionGet(options?: RequestOptions): Promise<any>;
  /** Create Stripe Customer Portal session */
  createBillingPortalSession(options?: RequestOptions): Promise<any>;
  /** Parse CLM batch and compute constructive vs actual placement demurrage clocks */
  analyzeClmdemurrage(options?: RequestOptions): Promise<any>;
  /** Public AAR S-918 AEI RFID tag decoder demo */
  demoAeiget(options?: RequestOptions): Promise<any>;
  /** Public AAR S-918 AEI RFID tag decoder demo (POST, max 256 KiB) */
  demoAeipost(options?: RequestOptions): Promise<any>;
  /** Public CLM demurrage clock debugger demo (max 256 KiB) */
  demoDemurrage(options?: RequestOptions): Promise<any>;
  /** Public UIC 12-digit EVN Luhn validator demo */
  demoEvnget(options?: RequestOptions): Promise<any>;
  /** Public UIC 12-digit EVN Luhn validator demo (POST, max 256 KiB) */
  demoEvnpost(options?: RequestOptions): Promise<any>;
  /** Public rate-limited rail inspection demo (max 256 KiB) */
  demoInspect(options?: RequestOptions): Promise<any>;
  /** Validate and decode 12-digit UIC European Vehicle Number (Luhn) via query parameter */
  validateEvnget(options?: RequestOptions): Promise<any>;
  /** Validate and decode 12-digit UIC European Vehicle Number (Luhn) via body */
  validateEvnpost(options?: RequestOptions): Promise<any>;
  /** Auto-detect and parse CLM, AEI tag/consist, EVN, Rail X12, or EU TEL TSI XML */
  parseRail(options?: RequestOptions): Promise<any>;
  /** Issue Ed25519 isomerica.receipt/v1 certificate */
  issueReceipt(options?: RequestOptions): Promise<any>;
  /** Verify Ed25519 isomerica.receipt/v1 certificate */
  verifyReceipt(options?: RequestOptions): Promise<any>;
  /** Authenticated byte-preserving shipper/consignee/city/rate PII redaction (1 unit) */
  redactRailPayload(options?: RequestOptions): Promise<any>;
  /** List inbound HTTP/SMTP webhook routes */
  listRoutes(options?: RequestOptions): Promise<any>;
  /** Create inbound HTTP/SMTP route (rh_* token) */
  createRoute(options?: RequestOptions): Promise<any>;
  /** Delete an inbound webhook route */
  deleteRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List Managed SFTP Pull sources */
  listSftppullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source synced with sftppoller */
  createSftppullSource(options?: RequestOptions): Promise<any>;
  /** Probe and return SHA-256 SSH host key fingerprints for a partner SFTP server */
  probeSftphostKey(options?: RequestOptions): Promise<any>;
  /** Get Managed SFTP Pull source details and recent runs */
  getSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update mutable Managed SFTP Pull source fields */
  updateSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete a Managed SFTP Pull source from both railhook and sftppoller */
  deleteSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause a Managed SFTP Pull source */
  pauseSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger an immediate synchronous poll on a pull source */
  pollSftppullSourceNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote the pending rotated SSH key to active */
  promoteSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate a pending SSH key version for zero-downtime rotation */
  rotateSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Request a free Sandbox API key via email (gated by lab.isomerica.net) */
  signupSandbox(options?: RequestOptions): Promise<any>;
  /** Audit EU TEL TSI Reg (EU) 2026/253 and eFTI 2027 readiness */
  auditTeltsi(options?: RequestOptions): Promise<any>;
  /** Current billing period usage and exact millicent estimate */
  getUsage(options?: RequestOptions): Promise<any>;
  /** Set hard monthly spend cap in cents and optional alert webhook URL */
  setSpendCap(options?: RequestOptions): Promise<any>;
  /** Strict validation returning 422 on structural errors */
  validateRail(options?: RequestOptions): Promise<any>;
  /** Synthesize X12 997 or 999 acknowledgment from Rail X12 payload */
  synthesizeX12Ack(options?: RequestOptions): Promise<any>;
}
