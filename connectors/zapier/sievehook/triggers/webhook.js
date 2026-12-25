module.exports = {
  key: "sievehook_webhook",
  noun: "Event",
  display: {
    label: "New SieveHook Webhook Event",
    description: "Triggers when sievehook.dev posts a signed webhook event to Zapier.",
  },
  operation: {
    type: "hook",
    performSubscribe: async (z, bundle) => ({ id: bundle.targetUrl }),
    performUnsubscribe: async () => ({}),
    perform: async (z, bundle) => [bundle.cleanedRequest],
    sample: { event: "sievehook.event", service: "sievehook", received_at: "2026-12-25T00:00:00Z" },
  },
};
