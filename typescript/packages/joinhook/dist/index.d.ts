export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class JoinHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Published Ed25519 verification keys for JoinHook proof-of-receipt certificates */
  getWellKnownReceiptKeysJson(options?: RequestOptions): Promise<any>;
  /** Liveness probe */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Configure monthly spend cap cents and threshold alert webhook */
  postV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** Configure monthly spend cap cents and threshold alert webhook */
  patchV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** List correlation barriers */
  getV1Barriers(options?: RequestOptions): Promise<any>;
  /** Create a correlation barrier */
  postV1Barriers(options?: RequestOptions): Promise<any>;
  /** Get barrier config & stats */
  getV1BarriersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Update barrier config */
  patchV1BarriersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Delete barrier */
  deleteV1BarriersId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List failed outbox deliveries */
  getV1BarriersIdDlq(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Replay failed outbox deliveries */
  postV1BarriersIdDlqReplay(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** List pending and resolved exception correlations */
  getV1BarriersIdExceptions(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Revoke an exception review link */
  deleteV1BarriersIdExceptionsReviewLinksReviewId(pathParams: { id: string; reviewId: string }, options?: RequestOptions): Promise<any>;
  /** Resolve a held discrepancy exception with a signed audit receipt */
  postV1BarriersIdExceptionsKeyHashResolve(pathParams: { id: string; keyHash: string }, options?: RequestOptions): Promise<any>;
  /** Mint a time-limited, action-scoped exception review link (/s/rev_<token>) */
  postV1BarriersIdExceptionsKeyHashReviewLink(pathParams: { id: string; keyHash: string }, options?: RequestOptions): Promise<any>;
  /** Barrier open/matched/discrepancy/timeout counters */
  getV1BarriersIdStats(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Metadata-only correlation status by raw key (HMAC lookup, zero payload cleartext) */
  getV1BarriersIdStatus(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout Session for Pro, Scale, or the 4-service Webhook Pipeline Bundle */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Customer Portal Session */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Stateless virtual-clock timeline simulator */
  postV1Eval(options?: RequestOptions): Promise<any>;
  /** Multiplexed slot ingest via X-Hook-Slot or match predicates */
  postV1InBarrierId(pathParams: { barrierId: string }, options?: RequestOptions): Promise<any>;
  /** Direct zero-glue per-slot ingest */
  postV1InBarrierIdSlot(pathParams: { barrierId: string; slot: string }, options?: RequestOptions): Promise<any>;
  /** Stateless virtual-clock timeline simulator */
  postV1PlaygroundEvaluate(options?: RequestOptions): Promise<any>;
  /** Issue a signed Ed25519 proof-of-receipt certificate */
  postV1ReceiptsIssue(options?: RequestOptions): Promise<any>;
  /** Verify an Ed25519 proof-of-receipt certificate and optional SHA-256 digest */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** List read-only share links */
  getV1Shares(options?: RequestOptions): Promise<any>;
  /** Create a time-limited read-only share link */
  postV1Shares(options?: RequestOptions): Promise<any>;
  /** Revoke a read-only share link */
  deleteV1SharesId(pathParams: { id: string }, options?: RequestOptions): Promise<any>;
  /** Provision a Sandbox API key */
  postV1Signup(options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe billing webhooks */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Inspect authenticated tenant and unified iso_suite_* bundle status */
  getV1SuiteStatus(options?: RequestOptions): Promise<any>;
  /** Stateless exact *big.Rat tolerance-band dry-run evaluator */
  postV1ToleranceEvaluate(options?: RequestOptions): Promise<any>;
}
