module.exports = {
  key: "post_v1_receipts_issue",
  noun: "Request",
  display: {
    label: "Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt",
    description: "Issue a signed isomerica.receipt/v1 Ed25519 proof-of-receipt certificate",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.edifacthook.dev/v1/receipts/issue",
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
