module.exports = {
  key: "post_v1_keys_sandbox",
  noun: "Request",
  display: {
    label: "Issue a free 256 KiB Sandbox test API key (r88_test_...)",
    description: "Issue a free 256 KiB Sandbox test API key (r88_test_...)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/keys/sandbox",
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
