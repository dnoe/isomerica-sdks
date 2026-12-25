module.exports = {
  key: "ledeshook_webhook",
  noun: "Event",
  display: {
    label: "New LedesHook Webhook Event",
    description: "Triggers when ledeshook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "ledeshook.event", service: "ledeshook", received_at: "2026-12-25T00:00:00Z" },
  },
};
