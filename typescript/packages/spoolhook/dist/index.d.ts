export const DEFAULT_BASE_URL: string;
export const DEFAULT_MAX_RESPONSE_BYTES: number;
export const SIGNATURE_HEADERS: readonly string[];
export interface ClientOptions { apiKey?: string; baseUrl?: string; timeoutMs?: number; maxResponseBytes?: number; fetchImpl?: typeof fetch; }
export interface RequestOptions { query?: Record<string, string | number | boolean | undefined>; body?: unknown; headers?: Record<string, string>; raw?: boolean; }
export interface VerifyOptions { rawBody: string | Uint8Array; headers: Record<string, string | undefined>; secret: string; toleranceSec?: number; nowUnix?: number; }
export class IsomericaAPIError extends Error { readonly status: number; readonly body: unknown; constructor(status: number, message: string, body: unknown); }
export function verifyHookSignature(opts: VerifyOptions): boolean;
export function verifyHookSignatureAsync(opts: VerifyOptions): Promise<boolean>;
export class SpoolHookClient {
  constructor(opts?: ClientOptions);
  request(method: string, path: string, options?: RequestOptions): Promise<any>;
  /** Liveness health check */
  getHealthz(options?: RequestOptions): Promise<any>;
  /** Update monthly spend cap and alert webhook URL */
  postV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** Update monthly spend cap and alert webhook URL */
  patchV1AccountSpendControls(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Checkout session for Pro or Scale plans */
  postV1BillingCheckout(options?: RequestOptions): Promise<any>;
  /** Create a Stripe Billing Portal session */
  postV1BillingPortal(options?: RequestOptions): Promise<any>;
  /** Inspect delivery status & sanitized attempt history */
  getV1EventsEventId(pathParams: { eventId: string }, options?: RequestOptions): Promise<any>;
  /** Submit public feature request or bug report */
  postV1Feedback(options?: RequestOptions): Promise<any>;
  /** Ingest a JSON webhook (up to 256 KiB) */
  postV1InQueueId(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** List configured push/pull queues */
  getV1Queues(options?: RequestOptions): Promise<any>;
  /** Create a push or behind-NAT pull queue */
  postV1Queues(options?: RequestOptions): Promise<any>;
  /** Get queue configuration and circuit status */
  getV1QueuesQueueId(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Update queue shaping, target URL, or paused_until maintenance hold */
  patchV1QueuesQueueId(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a queue and its pending deliveries */
  deleteV1QueuesQueueId(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Acknowledge a pull lease and immediately crypto-shred payload */
  postV1QueuesQueueIdAck(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** List dead-lettered events */
  getV1QueuesQueueIdDlq(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Replay dead-lettered events back into active delivery */
  postV1QueuesQueueIdDlqReplay(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Aggregate dead-lettered event counts by status, error class, and age */
  getV1QueuesQueueIdDlqStats(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Delete a dead-lettered event and clear its dedupe key */
  deleteV1QueuesQueueIdDlqEventId(pathParams: { queueId: string; eventId: string }, options?: RequestOptions): Promise<any>;
  /** Negative-acknowledge a pull lease with backoff or dead-letter */
  postV1QueuesQueueIdNack(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Long-poll a batch of encrypted webhooks from behind NAT */
  postV1QueuesQueueIdPull(pathParams: { queueId: string }, options?: RequestOptions): Promise<any>;
  /** Verify an isomerica.receipt/v1 Ed25519 proof-of-receipt certificate */
  postV1ReceiptsVerify(options?: RequestOptions): Promise<any>;
  /** Provision a free Sandbox tenant and API key */
  postV1Signup(options?: RequestOptions): Promise<any>;
  /** Record blocked signup CTA click analytics */
  postV1SignupDeclined(options?: RequestOptions): Promise<any>;
  /** Inspect current signup gate status */
  getV1SignupGate(options?: RequestOptions): Promise<any>;
  /** Join waitlist when signups are closed */
  postV1SignupWaitlist(options?: RequestOptions): Promise<any>;
  /** Receive signed Stripe subscription lifecycle webhooks */
  postV1StripeWebhook(options?: RequestOptions): Promise<any>;
  /** Inspect authenticated tenant and unified iso_suite_* bundle status */
  getV1SuiteStatus(options?: RequestOptions): Promise<any>;
}
