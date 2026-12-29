export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class EpcisHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Convert EPCIS between 1.2 XML, 2.0 JSON-LD, and 2.0 XML with Digital Link or URN identifiers */
  convertEpcis(options?: RequestOptions): Promise<any>;
  /** Decode GS1 SGTIN/SSCC/GLN URNs, Digital Link URIs, or GS1-128/DataMatrix/QR barcode strings */
  decodeGs1(options?: RequestOptions): Promise<any>;
  /** Decode GS1 identifier or barcode via POST body */
  decodeGs1Post(options?: RequestOptions): Promise<any>;
  /** Public EPCIS 1.2 <-> 2.0 converter demo (max 256 KiB) */
  demoConvert(options?: RequestOptions): Promise<any>;
  /** Public GS1 identifier & barcode decoder demo */
  demoDecode(options?: RequestOptions): Promise<any>;
  /** Public GS1 identifier & barcode decoder demo via POST body (max 256 KiB) */
  demoDecodePost(options?: RequestOptions): Promise<any>;
  /** Public rate-limited EPCIS inspection demo (max 256 KiB) */
  demoInspect(options?: RequestOptions): Promise<any>;
  /** Public aggregation tree verifier demo (max 256 KiB) */
  demoTree(options?: RequestOptions): Promise<any>;
  /** Parse, audit, and build aggregation tree for an EPCIS 1.2/2.0 document */
  parseEpcis(options?: RequestOptions): Promise<any>;
  /** Issue Ed25519 isomerica.receipt/v1 certificate */
  issueReceipt(options?: RequestOptions): Promise<any>;
  /** Verify Ed25519 isomerica.receipt/v1 certificate */
  verifyReceipt(options?: RequestOptions): Promise<any>;
  /** List inbound SMTP/HTTP routes */
  listRoutes(options?: RequestOptions): Promise<any>;
  /** Create inbound EPCIS route */
  createRoute(options?: RequestOptions): Promise<any>;
  /** Delete an inbound EPCIS route */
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
  /** Delete a Managed SFTP Pull source from both epcishook and sftppoller */
  deleteSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Pause a Managed SFTP Pull source */
  pauseSftppullSource(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Trigger an immediate synchronous poll on a pull source */
  pollSftppullSourceNow(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Promote the pending rotated SSH key to active */
  promoteSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Generate a pending SSH key version for zero-downtime rotation */
  rotateSftppullSourceKey(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Verify SSCC -> Case -> SGTIN aggregation hierarchy and chronology (metered) */
  verifyAggregationTree(options?: RequestOptions): Promise<any>;
  /** Current period metered event usage and bill estimate */
  getUsage(options?: RequestOptions): Promise<any>;
  /** Set hard monthly spend cap in cents and optional alert webhook URL */
  setSpendCap(options?: RequestOptions): Promise<any>;
  /** Validate EPCIS against DSCSA, TraceLink, McKesson, Cencora, Cardinal, FSMA 204, or Sunrise 2027 */
  validateEpcis(options?: RequestOptions): Promise<any>;
}
