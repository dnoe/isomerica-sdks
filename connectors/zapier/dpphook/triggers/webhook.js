module.exports = {
  key: "dpphook_webhook",
  noun: "Event",
  display: {
    label: "New DPPHook Webhook Event",
    description: "Triggers when dpphook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "dpphook.event", service: "dpphook", received_at: "2026-12-25T00:00:00Z" },
  },
};
