module.exports = {
  key: "spoolhook_webhook",
  noun: "Event",
  display: {
    label: "New SpoolHook Webhook Event",
    description: "Triggers when spoolhook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "spoolhook.event", service: "spoolhook", received_at: "2026-12-25T00:00:00Z" },
  },
};
