module.exports = {
  key: "post_v1_parse",
  noun: "Request",
  display: {
    label: "Parse LEDES 1998B / 98BI V2 / XML 2.0/2.1 into ledeshook.inv",
    description: "Parse LEDES 1998B / 98BI V2 / XML 2.0/2.1 into ledeshook.invoice/v1 JSON + portal diagnostics",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ledeshook.dev/v1/parse",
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
