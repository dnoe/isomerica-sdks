module.exports = {
  key: "maphook_webhook",
  noun: "Event",
  display: {
    label: "New MapHook Webhook Event",
    description: "Triggers when maphook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "maphook.event", service: "maphook", received_at: "2026-12-25T00:00:00Z" },
  },
};
