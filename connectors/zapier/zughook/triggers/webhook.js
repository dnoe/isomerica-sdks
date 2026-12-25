module.exports = {
  key: "zughook_webhook",
  noun: "Event",
  display: {
    label: "New ZugHook Webhook Event",
    description: "Triggers when zughook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "zughook.event", service: "zughook", received_at: "2026-12-25T00:00:00Z" },
  },
};
