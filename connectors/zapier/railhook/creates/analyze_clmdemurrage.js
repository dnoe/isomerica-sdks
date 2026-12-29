module.exports = {
  key: "analyze_clmdemurrage",
  noun: "Request",
  display: {
    label: "Parse CLM batch and compute constructive vs actual placement",
    description: "Parse CLM batch and compute constructive vs actual placement demurrage clocks",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.railhook.dev/v1/clm/demurrage",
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
