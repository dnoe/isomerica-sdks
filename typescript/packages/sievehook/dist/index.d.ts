export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class SieveHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Service liveness check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** List 1-click inbound provider webhook signature verification presets */
  getV1AuthPresets(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout session for Pro or Scale plans */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session for the authenticated tenant */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Update monthly spend cap and alert webhook URL */
  postV1BillingSpendControls(options?: RequestOptions): Promise<any>;
  /** Update monthly spend cap and alert webhook URL */
  patchV1BillingSpendControls(options?: RequestOptions): Promise<any>;
  /** Submit a product feature request or issue report */
  postV1Feedback(options?: RequestOptions): Promise<any>;
  /** Ingest and filter a JSON webhook (up to 256 KiB) */
  postV1InRouteId(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Dry-run AST filter rules and dedupe key extraction statelessly */
  postV1PlaygroundEvaluate(options?: RequestOptions): Promise<any>;
  /** List curated filter AST and Contract-Guard webhook recipes */
  getV1Recipes(options?: RequestOptions): Promise<any>;
  /** Get a curated filter & contract-guard recipe by ID */
  getV1RecipesRecipeId(pathParams: { recipeId: string }, options?: RequestOptions): Promise<any>;
  /** List configured filter routes */
  getV1Routes(options?: RequestOptions): Promise<any>;
  /** Create a filter & deduplication route */
  postV1Routes(options?: RequestOptions): Promise<any>;
  /** Get route configuration and live statistics */
  getV1RoutesRouteId(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Update a filter & deduplication route */
  patchV1RoutesRouteId(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a route */
  deleteV1RoutesRouteId(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Reset active dedupe hashes for a route */
  deleteV1RoutesRouteIdDedupe(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Verify GCS bucket access marker for SA impersonation object dedupe */
  postV1RoutesRouteIdGcsVerify(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Inspect egress bytes saved and per-rule drop counts */
  getV1RoutesRouteIdStats(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Dry-run stored route rules against sample JSON */
  postV1RoutesRouteIdTest(pathParams: { routeId: string }, options?: RequestOptions): Promise<any>;
  /** Provision a free Sandbox tenant and API key */
  postV1Signup(options?: RequestOptions): Promise<any>;
  /** Record signup-closed CTA click analytics */
  postV1SignupDeclined(options?: RequestOptions): Promise<any>;
  /** Check current signup gate availability */
  getV1SignupGate(options?: RequestOptions): Promise<any>;
  /** Join the signup waitlist when signups are closed */
  postV1SignupWaitlist(options?: RequestOptions): Promise<any>;
  /** Handle signed Stripe subscription and checkout lifecycle webhooks */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Inspect authenticated tenant and unified iso_suite_* bundle status */
  getV1SuiteStatus(options?: RequestOptions): Promise<any>;
}
