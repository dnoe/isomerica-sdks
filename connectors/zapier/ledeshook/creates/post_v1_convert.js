module.exports = {
  key: "post_v1_convert",
  noun: "Request",
  display: {
    label: "Lossless cross-dialect LEDES conversion (with optional JSON ",
    description: "Lossless cross-dialect LEDES conversion (with optional JSON currency/tax overlay)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ledeshook.dev/v1/convert",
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
