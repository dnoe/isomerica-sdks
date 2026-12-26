module.exports = {
  key: "post_v1_receipts_verify",
  noun: "Request",
  display: {
    label: "Verify an Ed25519 proof-of-receipt certificate and optional ",
    description: "Verify an Ed25519 proof-of-receipt certificate and optional SHA-256 digest",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.joinhook.dev/v1/receipts/verify",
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
