module.exports = {
  key: "parse_epcis",
  noun: "Request",
  display: {
    label: "Parse, audit, and build aggregation tree for an EPCIS 1.2/2.",
    description: "Parse, audit, and build aggregation tree for an EPCIS 1.2/2.0 document",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.epcishook.dev/v1/parse",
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
