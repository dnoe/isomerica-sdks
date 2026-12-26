module.exports = {
  key: "post_v1_send",
  noun: "Request",
  display: {
    label: "Dispatch validated cXML to partner endpoint and parse synchr",
    description: "Dispatch validated cXML to partner endpoint and parse synchronous Response",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/send",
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
