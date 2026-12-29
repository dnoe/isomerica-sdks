export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class CxmlHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** List published Ed25519 proof-of-receipt verification keys */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Service health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Mint a new API key and revoke prior keys for the authenticated tenant */
  postV1AuthRotateKey(options?: RequestOptions): Promise<any>;
  /** Provision a free Sandbox API key by email (gated by lab.isomerica.net) */
  postV1AuthSandboxKey(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout session for Metered Pro or Platform / OEM */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Customer Portal session for the authenticated tenant */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Convert Shopify /cart.js JSON + punchout_token into a PunchOut return payload (1 unit) */
  postV1ConnectorsShopifyCartReturn(options?: RequestOptions): Promise<any>;
  /** Convert cXML OrderRequest or canonical JSON into Shopify Admin Draft Order JSON (1 unit) */
  postV1ConnectorsShopifyDraftOrder(options?: RequestOptions): Promise<any>;
  /** Convert WooCommerce Store API cart JSON + punchout_token into a PunchOut return payload (1 unit) */
  postV1ConnectorsWoocommerceCartReturn(options?: RequestOptions): Promise<any>;
  /** Convert cXML OrderRequest or canonical JSON into WooCommerce REST v3 Order JSON (1 unit) */
  postV1ConnectorsWoocommerceOrder(options?: RequestOptions): Promise<any>;
  /** Virtual Buyer Harness — simulate cart return, OrderRequest, InvoiceDetailRequest + 3-way match, or custom XML audit */
  postV1DemoBuyerHarnessRoundtrip(options?: RequestOptions): Promise<any>;
  /** Virtual Ariba/Coupa/OCI Buyer Harness — generate PunchOutSetupRequest and sealed demo token */
  postV1DemoBuyerHarnessSetup(options?: RequestOptions): Promise<any>;
  /** Public demo translator for Shopify and WooCommerce PunchOut carts and cXML OrderRequests */
  postV1DemoConnectorsTranslate(options?: RequestOptions): Promise<any>;
  /** Public unauthenticated pre-flight workbench for cXML 1.2 and SAP OCI payloads (48 KiB max) */
  postV1DemoInspect(options?: RequestOptions): Promise<any>;
  /** PunchOut Simulator — deliver cart payload to built-in loopback receiver or SSRF-checked HTTPS webhook */
  postV1DemoPunchoutSimDeliver(options?: RequestOptions): Promise<any>;
  /** PunchOut Simulator — build PunchOutOrderMessage XML or SAP OCI NEW_ITEM HTML auto-post form from mock cart */
  postV1DemoPunchoutSimReturn(options?: RequestOptions): Promise<any>;
  /** PunchOut Simulator — generate simulated PunchOutSetupRequest or SAP OCI launch params and sealed token */
  postV1DemoPunchoutSimSetup(options?: RequestOptions): Promise<any>;
  /** Generate reconciled cXML 1.2 from cxmlhook.document/v1 JSON */
  postV1Generate(options?: RequestOptions): Promise<any>;
  /** Inbound Ariba/Coupa/Jaggaer cXML 1.2 webhook endpoint */
  postV1InboundTenantIdCxml(pathParams: { tenantId: string }, options?: RequestOptions): Promise<any>;
  /** Inbound SAP OCI 4.0/5.0 PunchOut form POST redirect endpoint */
  postV1InboundTenantIdOci(pathParams: { tenantId: string }, options?: RequestOptions): Promise<any>;
  /** Inbound Stripe webhook signed with Stripe-Signature for PO-matched cXML invoice translation */
  postV1InboundTenantIdStripe(pathParams: { tenantId: string }, options?: RequestOptions): Promise<any>;
  /** Parse cXML or multipart/related into cxmlhook.document/v1 */
  postV1Parse(options?: RequestOptions): Promise<any>;
  /** List buyer partners */
  getV1Partners(options?: RequestOptions): Promise<any>;
  /** Create buyer partner */
  postV1Partners(options?: RequestOptions): Promise<any>;
  /** Get buyer partner by ID */
  getV1PartnersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update buyer partner by ID */
  patchV1PartnersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete buyer partner by ID */
  deleteV1PartnersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Exchange sealed ptok_v1_... token + cart JSON for cXML or SAP OCI auto-post HTML */
  postV1PunchoutReturn(options?: RequestOptions): Promise<any>;
  /** Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List @in.cxmlhook.dev SMTP routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create SMTP route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get SMTP route by ID */
  getV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update SMTP route by ID */
  patchV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete SMTP route by ID */
  deleteV1RoutesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Send a signed test webhook event to an SMTP route's webhook URL */
  postV1RoutesIdTest(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Dispatch validated cXML to partner endpoint and parse synchronous Response */
  postV1Send(options?: RequestOptions): Promise<any>;
  /** List Managed SFTP Pull sources and quotas */
  getV1SftpPullSources(options?: RequestOptions): Promise<any>;
  /** Create a Managed SFTP Pull source delivering parsed cXML webhooks */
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
  /** Translate Stripe invoice.finalized webhook to Coupa/Ariba InvoiceDetailRequest */
  postV1StripeBridge(options?: RequestOptions): Promise<any>;
  /** Stripe billing lifecycle webhook receiver */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Current period usage and spend breakdown */
  getV1Usage(options?: RequestOptions): Promise<any>;
  /** Set hard USD spend cap, alert webhook URL, and Stripe Bridge webhook secret */
  putV1UsageCap(options?: RequestOptions): Promise<any>;
  /** Run buyer-network pre-flight checks (Ariba, Coupa, Jaggaer, Oracle) */
  postV1Validate(options?: RequestOptions): Promise<any>;
}
