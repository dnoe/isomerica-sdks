module.exports = {
  key: "post_v1_parse",
  noun: "Request",
  display: {
    label: "Extract embedded XML (if PDF/A-3) and parse CII/UBL into can",
    description: "Extract embedded XML (if PDF/A-3) and parse CII/UBL into canonical zughook.invoice/v1 int64 JSON with optional webhook forwarding",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://zughook.dev/v1/parse",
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
