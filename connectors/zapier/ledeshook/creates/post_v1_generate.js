module.exports = {
  key: "post_v1_generate",
  noun: "Request",
  display: {
    label: "Serialize ledeshook.invoice/v1 JSON into deterministic 1998B",
    description: "Serialize ledeshook.invoice/v1 JSON into deterministic 1998B, 98BI V2, or XML 2.1",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ledeshook.dev/v1/generate",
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
