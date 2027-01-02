export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class DPPHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Decode GS1 Digital Link or barcode (authenticated) */
  postV1Decode(options?: RequestOptions): Promise<any>;
  /** Decode GS1 Digital Link URI or barcode string (demo) */
  postV1DemoDecode(options?: RequestOptions): Promise<any>;
  /** Generate an Art. 13 GS1 Digital Link QR code SVG (demo) */
  postV1DemoQr(options?: RequestOptions): Promise<any>;
  /** Deterministically redact identifiers preserving Mod-10 check digits (demo) */
  postV1DemoRedact(options?: RequestOptions): Promise<any>;
  /** Split a Battery Passport into public/recycler/authority view (demo) */
  postV1DemoSplit(options?: RequestOptions): Promise<any>;
  /** Validate a DPP JSON-LD payload (unbilled demo, 1 MiB max) */
  postV1DemoValidate(options?: RequestOptions): Promise<any>;
  /** Generate Art. 13 QR SVG or PNG (authenticated) */
  postV1Qr(options?: RequestOptions): Promise<any>;
  /** Redact DPP identifiers (authenticated) */
  postV1Redact(options?: RequestOptions): Promise<any>;
  /** List inbound webhook routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create inbound webhook route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Split Battery Passport by Annex XIII role (authenticated) */
  postV1Split(options?: RequestOptions): Promise<any>;
  /** Inspect current period passport unit usage and bill */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Update monthly hard spend cap in cents */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
  /** Validate DPP JSON-LD (authenticated, optional Ed25519 receipt) */
  postV1Validate(options?: RequestOptions): Promise<any>;
}
