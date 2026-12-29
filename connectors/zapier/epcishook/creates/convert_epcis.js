module.exports = {
  key: "convert_epcis",
  noun: "Request",
  display: {
    label: "Convert EPCIS between 1.2 XML, 2.0 JSON-LD, and 2.0 XML with",
    description: "Convert EPCIS between 1.2 XML, 2.0 JSON-LD, and 2.0 XML with Digital Link or URN identifiers",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.epcishook.dev/v1/convert",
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
