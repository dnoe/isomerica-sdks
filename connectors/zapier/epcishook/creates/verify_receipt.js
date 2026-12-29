module.exports = {
  key: "verify_receipt",
  noun: "Request",
  display: {
    label: "Verify Ed25519 isomerica.receipt/v1 certificate",
    description: "Verify Ed25519 isomerica.receipt/v1 certificate",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.epcishook.dev/v1/receipts/verify",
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
