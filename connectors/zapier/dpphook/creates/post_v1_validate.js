module.exports = {
  key: "post_v1_validate",
  noun: "Request",
  display: {
    label: "Validate DPP JSON-LD (authenticated, optional Ed25519 receip",
    description: "Validate DPP JSON-LD (authenticated, optional Ed25519 receipt)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.dpphook.dev/v1/validate",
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
