module.exports = {
  key: "parse_schedule",
  noun: "Request",
  display: {
    label: "Parse .xer or MSPDI .xml to xerhook.schedule/v1 JSON",
    description: "Parse .xer or MSPDI .xml to xerhook.schedule/v1 JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/parse",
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
