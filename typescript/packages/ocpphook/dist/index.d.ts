export const DEFAULT_BASE_URL: string;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class OcppHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Liveness and service version health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Issue free 2-charger sandbox API key */
  createSandboxKeyAuthAlias(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout Session for starter, network, or scale */
  createBillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create customer-scoped Stripe Billing Portal session */
  createBillingPortal(options?: RequestOptions): Promise<any>;
  /** List registered Charge Point IDs */
  listChargers(options?: RequestOptions): Promise<any>;
  /** Provision Charge Point ID and Basic Auth credentials */
  createCharger(options?: RequestOptions): Promise<any>;
  /** Rotate charger Basic Auth password or metadata */
  updateCharger(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Delete registered Charge Point ID */
  deleteCharger(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Send serialized unified or raw downlink OCPP CALL */
  sendChargerCall(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Live volatile-RAM charger WebSocket status */
  getChargerStatus(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Unauthenticated virtual charger / RPC inspector endpoint */
  demoInspect(options?: RequestOptions): Promise<any>;
  /** Unauthenticated Eichrecht OCMF signature & energy delta verifier (20 req/min) */
  demoVerifyOcmf(options?: RequestOptions): Promise<any>;
  /** Calculate monthly bill breakdown for a plan and charger count */
  demoPricing(options?: RequestOptions): Promise<any>;
  /** Sync up to 50,000 SHA-256(idTag) tokens for edge Authorize fallback */
  syncIdtags(options?: RequestOptions): Promise<any>;
  /** Delete pre-hashed idTag token */
  deleteIdtag(pathParams: { sha256Hex: string }, options?: RequestOptions): Promise<any>;
  /** List dynamic site load-balancing groups (Network / Scale) */
  listLoadGroups(options?: RequestOptions): Promise<any>;
  /** Create a dynamic site load-balancing group (Network / Scale) */
  createLoadGroup(options?: RequestOptions): Promise<any>;
  /** Get a load group */
  getLoadGroup(pathParams: { groupId: string }, options?: RequestOptions): Promise<any>;
  /** Update a load group */
  updateLoadGroup(pathParams: { groupId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a load group */
  deleteLoadGroup(pathParams: { groupId: string }, options?: RequestOptions): Promise<any>;
  /** Compute water-filling site power limits and dispatch OCPP SetChargingProfile */
  rebalanceLoadGroup(pathParams: { groupId: string }, options?: RequestOptions): Promise<any>;
  /** Stateless OCPP 1.6-J / 2.0.1 frame normalization and trace linting */
  normalizeFrame(options?: RequestOptions): Promise<any>;
  /** Verify German Eichrecht OCMF ECDSA signed metering frame (paid plans) */
  verifyOcmf(options?: RequestOptions): Promise<any>;
  /** Emit OCPI 2.2.1 Location, Session, or CDR object from exact integer EVSE units */
  emitOcpi(options?: RequestOptions): Promise<any>;
  /** List webhook routes */
  listRoutes(options?: RequestOptions): Promise<any>;
  /** Create HMAC-SHA256 webhook and Authorize callout route */
  createRoute(options?: RequestOptions): Promise<any>;
  /** Get route */
  getRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update route */
  updateRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete route */
  deleteRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send signed ocpphook.event/v1 test webhook */
  testRoute(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Issue free 2-charger sandbox API key */
  createSandboxKey(options?: RequestOptions): Promise<any>;
  /** Process signed Stripe billing lifecycle webhook events */
  handleStripeWebhook(options?: RequestOptions): Promise<any>;
  /** Monthly active chargers and hard spend cap */
  getUsage(options?: RequestOptions): Promise<any>;
  /** Set hard monthly spend cap in USD cents */
  updateUsageCap(options?: RequestOptions): Promise<any>;
}
