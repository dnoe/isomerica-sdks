module.exports = {
  key: "post_v1_labels",
  noun: "Request",
  display: {
    label: "Generate 4x6 GS1-128 / UCC-128 ZPL or pure-Go PDF shipping l",
    description: "Generate 4x6 GS1-128 / UCC-128 ZPL or pure-Go PDF shipping labels from an X12 856 ASN",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.x12hook.dev/v1/labels",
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
