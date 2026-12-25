module.exports = {
  key: "edifacthook_webhook",
  noun: "Event",
  display: {
    label: "New EdifactHook Webhook Event",
    description: "Triggers when edifacthook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "edifacthook.event", service: "edifacthook", received_at: "2026-12-25T00:00:00Z" },
  },
};
