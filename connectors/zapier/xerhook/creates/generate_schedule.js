module.exports = {
  key: "generate_schedule",
  noun: "Request",
  display: {
    label: "Generate clean .xer or MSPDI .xml from Domain JSON",
    description: "Generate clean .xer or MSPDI .xml from Domain JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/generate",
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
