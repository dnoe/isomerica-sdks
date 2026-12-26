module.exports = {
  key: "post_v1_generate",
  noun: "Request",
  display: {
    label: "Generate reconciled cXML 1.2 from cxmlhook.document/v1 JSON",
    description: "Generate reconciled cXML 1.2 from cxmlhook.document/v1 JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/generate",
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
