module.exports = {
  key: "post_v1_tolerance_evaluate",
  noun: "Request",
  display: {
    label: "Stateless exact *big.Rat tolerance-band dry-run evaluator",
    description: "Stateless exact *big.Rat tolerance-band dry-run evaluator",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.joinhook.dev/v1/tolerance/evaluate",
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
