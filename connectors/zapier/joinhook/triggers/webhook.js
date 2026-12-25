module.exports = {
  key: "joinhook_webhook",
  noun: "Event",
  display: {
    label: "New JoinHook Webhook Event",
    description: "Triggers when joinhook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "joinhook.event", service: "joinhook", received_at: "2026-12-25T00:00:00Z" },
  },
};
