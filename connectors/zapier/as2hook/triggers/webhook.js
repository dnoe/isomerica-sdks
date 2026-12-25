module.exports = {
  key: "as2hook_webhook",
  noun: "Event",
  display: {
    label: "New AS2Hook Webhook Event",
    description: "Triggers when as2hook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "as2hook.event", service: "as2hook", received_at: "2026-12-25T00:00:00Z" },
  },
};
