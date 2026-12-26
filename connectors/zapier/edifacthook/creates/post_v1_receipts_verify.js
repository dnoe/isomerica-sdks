module.exports = {
  key: "post_v1_receipts_verify",
  noun: "Request",
  display: {
    label: "Verify an isomerica.receipt/v1 Ed25519 signature and optiona",
    description: "Verify an isomerica.receipt/v1 Ed25519 signature and optional payload digest",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.edifacthook.dev/v1/receipts/verify",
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
