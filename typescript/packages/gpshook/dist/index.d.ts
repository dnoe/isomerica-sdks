export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class GpsHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Service health probe */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Ingest OsmAnd / Traccar HTTP GET tracker fix */
  getIngestOsmand(options?: RequestOptions): Promise<any>;
  /** Ingest OsmAnd / Traccar HTTP POST tracker fix */
  postIngestOsmand(options?: RequestOptions): Promise<any>;
  /** Request 5-device sandbox API key */
  postV1AuthSandboxKey(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout Session for starter, fleet, or scale */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Redirect to customer-scoped Stripe Billing Portal session */
  getV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Create customer-scoped Stripe Billing Portal session */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Stateless hex/binary/ASCII decode to gpshook.telemetry/v1 or GeoJSON */
  postV1Decode(options?: RequestOptions): Promise<any>;
  /** Public hex/ASCII packet dissector for the web workbench */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** Calculate exact monthly bill breakdown for a plan and device count */
  getV1DemoPricing(options?: RequestOptions): Promise<any>;
  /** Simulate OpenStreetMap fleet routes and derived events (trip.started, trip.ended, idle.exceeded, geofence.dwell) without storage */
  postV1DemoSimulate(options?: RequestOptions): Promise<any>;
  /** List registered masked devices */
  getV1Devices(options?: RequestOptions): Promise<any>;
  /** Register tracker IMEI (SHA-256 allowlist) */
  postV1Devices(options?: RequestOptions): Promise<any>;
  /** Deregister device IMEI and close active socket */
  deleteV1DevicesImei(pathParams: { imei: string }, options?: RequestOptions): Promise<any>;
  /** Send downlink Codec 12 or Queclink AT+GT command */
  postV1DevicesImeiCommand(pathParams: { imei: string }, options?: RequestOptions): Promise<any>;
  /** Live volatile-RAM socket health */
  getV1DevicesImeiStatus(pathParams: { imei: string }, options?: RequestOptions): Promise<any>;
  /** List circle and polygon geofences (Fleet / Scale) */
  getV1Geofences(options?: RequestOptions): Promise<any>;
  /** Create a circle or polygon geofence using integer 1e-7 degree coordinates (Fleet / Scale) */
  postV1Geofences(options?: RequestOptions): Promise<any>;
  /** Evaluate geofence enter/exit transitions and ignition-to-ignition trip rollups on a batch of telemetry events */
  postV1GeofencesEvaluate(options?: RequestOptions): Promise<any>;
  /** Get a geofence */
  getV1GeofencesGeofenceId(pathParams: { geofenceId: string }, options?: RequestOptions): Promise<any>;
  /** Update a geofence */
  putV1GeofencesGeofenceId(pathParams: { geofenceId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a geofence */
  deleteV1GeofencesGeofenceId(pathParams: { geofenceId: string }, options?: RequestOptions): Promise<any>;
  /** List API keys for the authenticated tenant */
  getV1Keys(options?: RequestOptions): Promise<any>;
  /** Mint a new API key with optional revocation of the caller key */
  postV1KeysRotate(options?: RequestOptions): Promise<any>;
  /** Revoke an API key by prefix (cannot revoke the last active key) */
  deleteV1KeysPrefix(pathParams: { prefix: string }, options?: RequestOptions): Promise<any>;
  /** Verify an Ed25519 proof-of-receipt certificate and optional payload SHA-256 digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List webhook routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create HMAC-SHA256 webhook destination */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get webhook route metadata (secret omitted) */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update webhook route settings */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete webhook route */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Rotate HMAC-SHA256 webhook signing secret */
  postV1RoutesIdRotateSecret(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a synthetic signed test telemetry event without enqueueing retries */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Request 5-device sandbox API key (alias of /v1/auth/sandbox-key) */
  postV1SandboxKey(options?: RequestOptions): Promise<any>;
  /** Stripe billing webhook receiver */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Monthly active devices, packet count, and hard spend cap */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Set hard monthly spend cap in USD cents */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
}
