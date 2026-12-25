module.exports = {
  key: "gpshook_webhook",
  noun: "Event",
  display: {
    label: "New GpsHook Webhook Event",
    description: "Triggers when gpshook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "gpshook.event", service: "gpshook", received_at: "2026-12-25T00:00:00Z" },
  },
};
