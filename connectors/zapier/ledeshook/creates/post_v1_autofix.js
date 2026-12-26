module.exports = {
  key: "post_v1_autofix",
  noun: "Request",
  display: {
    label: "Deterministically repair delimiters, line numbers, IF/IE uni",
    description: "Deterministically repair delimiters, line numbers, IF/IE units, billing dates, and int64 rounding/totals",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ledeshook.dev/v1/autofix",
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
