module.exports = {
  key: "x12hook_webhook",
  noun: "Event",
  display: {
    label: "New X12Hook Webhook Event",
    description: "Triggers when x12hook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "x12hook.event", service: "x12hook", received_at: "2026-12-25T00:00:00Z" },
  },
};
