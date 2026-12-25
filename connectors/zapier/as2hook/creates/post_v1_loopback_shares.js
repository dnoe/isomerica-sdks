module.exports = {
  key: "post_v1_loopback_shares",
  noun: "Request",
  display: {
    label: "Create a time-limited, revocable read-only AS2 loopback conf",
    description: "Create a time-limited, revocable read-only AS2 loopback conformance report",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.as2hook.dev/v1/loopback/shares",
        method: "POST",
        headers: {
          Authorization: `Bearer ${bundle.authData.apiKey}`,
          "Content-Type": "application/json",
        },
        body: bundle.inputData.payload_json ? JSON.parse(bundle.inputData.payload_json) : undefined,
      });
      return res.data;
    },
    sample: { ok: true },
  },
};
