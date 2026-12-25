module.exports = {
  key: "demo_diff",
  noun: "Request",
  display: {
    label: "Unauthenticated sandbox baseline vs. update schedule diff",
    description: "Unauthenticated sandbox baseline vs. update schedule diff",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/demo/diff",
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
