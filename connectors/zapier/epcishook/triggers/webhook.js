module.exports = {
  key: "epcishook_webhook",
  noun: "Event",
  display: {
    label: "New EpcisHook Webhook Event",
    description: "Triggers when epcishook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "epcishook.event", service: "epcishook", received_at: "2026-12-25T00:00:00Z" },
  },
};
