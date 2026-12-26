module.exports = {
  key: "post_v1_lint",
  noun: "Request",
  display: {
    label: "Structural & checksum audit without transaction normalizatio",
    description: "Structural & checksum audit without transaction normalization (BAI2, MT940, camt.052, camt.053, camt.054, pain.002, NACHA, pain.001)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/lint",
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
