export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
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
  /** Get tenant Stripe EV session billing bridge tariff config (redacted) */
  getBillingBridge(options?: RequestOptions): Promise<any>;
  /** Configure tenant Stripe EV session billing bridge rates and encrypted Stripe key (paid plans) */
  putBillingBridge(options?: RequestOptions): Promise<any>;
  /** Delete tenant Stripe EV session billing bridge config */
  deleteBillingBridge(options?: RequestOptions): Promise<any>;
  /** Rate an EV charging session (Wh/OCMF/frame) and optionally dispatch to Stripe (paid plans) */
  chargeEvsession(options?: RequestOptions): Promise<any>;
  /** Attach, update, or remove the OCPI 2.2.1 Roaming add-on (+$49/mo + $25/mo extra partner) or start standalone ocpi_only checkout */
  manageOcpiaddon(options?: RequestOptions): Promise<any>;
  /** Create Stripe Checkout Session for starter, network, or scale */
  createBillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create customer-scoped Stripe Billing Portal session */
  createBillingPortal(options?: RequestOptions): Promise<any>;
  /** List registered Charge Point IDs */
  listChargers(options?: RequestOptions): Promise<any>;
  /** Provision Charge Point ID and Basic Auth credentials */
  createCharger(options?: RequestOptions): Promise<any>;
  /** List live WebSocket ONLINE/OFFLINE presence for all tenant chargers */
  listChargerStatuses(options?: RequestOptions): Promise<any>;
  /** Rotate charger Basic Auth password or metadata */
  updateCharger(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Delete registered Charge Point ID */
  deleteCharger(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Send serialized unified or raw downlink OCPP CALL */
  sendChargerCall(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Get vendor provisioning steps, QR matrix, and live WebSocket status for one charger */
  getChargerSetup(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Live volatile-RAM charger WebSocket status */
  getChargerStatus(pathParams: { cpId: string }, options?: RequestOptions): Promise<any>;
  /** Simulate exact int64 EV charging session billing and Stripe PaymentIntent/MeterEvent payload */
  demoBillingSimulate(options?: RequestOptions): Promise<any>;
  /** Unauthenticated virtual charger / RPC inspector endpoint */
  demoInspect(options?: RequestOptions): Promise<any>;
  /** Unauthenticated Eichrecht OCMF signature & energy delta verifier (20 req/min) */
  demoVerifyOcmf(options?: RequestOptions): Promise<any>;
  /** Sign an ISO 15118 Plug & Charge CSR with an ephemeral sandbox V2G Sub-CA */
  demoPnCsign(options?: RequestOptions): Promise<any>;
  /** Calculate monthly bill breakdown for a plan and charger count */
  demoPricing(options?: RequestOptions): Promise<any>;
  /** Generate vendor-specific OCPP WebSocket provisioning instructions and QR code matrix */
  demoSetupWizard(options?: RequestOptions): Promise<any>;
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
  /** Get OCPI 2.2.1 CPO identity, open-data feed flag, and ZDR pull proxy settings */
  getOcpiconfig(options?: RequestOptions): Promise<any>;
  /** Update OCPI 2.2.1 CPO identity, open-data feed flag, and ZDR pull proxy webhook */
  updateOcpiconfig(options?: RequestOptions): Promise<any>;
  /** Emit OCPI 2.2.1 Location, Session, or CDR object from exact integer EVSE units */
  emitOcpi(options?: RequestOptions): Promise<any>;
  /** List static OCPI 2.2.1 locations and EVSE-to-cp_id mappings */
  listOcpilocations(options?: RequestOptions): Promise<any>;
  /** Create or update an OCPI 2.2.1 location and EVSE-to-cp_id mapping */
  upsertOcpilocation(options?: RequestOptions): Promise<any>;
  /** Get one OCPI location mapping */
  getOcpilocation(pathParams: { locationId: string }, options?: RequestOptions): Promise<any>;
  /** Upsert an OCPI location by ID */
  putOcpilocationById(pathParams: { locationId: string }, options?: RequestOptions): Promise<any>;
  /** Delete an OCPI location mapping */
  deleteOcpilocation(pathParams: { locationId: string }, options?: RequestOptions): Promise<any>;
  /** List OCPI 2.2.1 roaming partners and quota */
  listOcpipartners(options?: RequestOptions): Promise<any>;
  /** Create an OCPI 2.2.1 partner and mint one-time TOKEN_A */
  createOcpipartner(options?: RequestOptions): Promise<any>;
  /** Get OCPI partner status and push counters */
  getOcpipartner(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Update OCPI partner display name or realtime Authorize flag */
  updateOcpipartner(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Delete OCPI partner and revoke tokens */
  deleteOcpipartner(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Initiate outbound OCPI 2.2.1 credentials handshake using partner versions_url and token_a */
  connectOcpipartner(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Rotate OCPI partner handshake TOKEN_A */
  rotateOcpipartnerToken(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** Push all published locations and tariffs to an active OCPI partner */
  syncOcpipartner(pathParams: { partnerId: string }, options?: RequestOptions): Promise<any>;
  /** List static OCPI 2.2.1 tariffs */
  listOcpitariffs(options?: RequestOptions): Promise<any>;
  /** Validate and upsert an OCPI 2.2.1 tariff and push to active partners */
  upsertOcpitariff(options?: RequestOptions): Promise<any>;
  /** Get one OCPI tariff */
  getOcpitariff(pathParams: { tariffId: string }, options?: RequestOptions): Promise<any>;
  /** Upsert an OCPI tariff by ID */
  putOcpitariffById(pathParams: { tariffId: string }, options?: RequestOptions): Promise<any>;
  /** Delete an OCPI tariff */
  deleteOcpitariff(pathParams: { tariffId: string }, options?: RequestOptions): Promise<any>;
  /** Sign an ISO 15118 Plug & Charge CSR and optionally push CertificateSigned to a live charger (paid plans) */
  signPnCcsr(options?: RequestOptions): Promise<any>;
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
