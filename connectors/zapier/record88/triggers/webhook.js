module.exports = {
  key: "record88_webhook",
  noun: "Event",
  display: {
    label: "New Record88 Webhook Event",
    description: "Triggers when record88.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "record88.event", service: "record88", received_at: "2026-12-25T00:00:00Z" },
  },
};
