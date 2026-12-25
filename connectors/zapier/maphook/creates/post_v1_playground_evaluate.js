module.exports = {
  key: "post_v1_playground_evaluate",
  noun: "Request",
  display: {
    label: "Evaluate an output-shaped mapping program against sample JSO",
    description: "Evaluate an output-shaped mapping program against sample JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/playground/evaluate",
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
