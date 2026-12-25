module.exports = {
  key: "post_v1_demo_infer",
  noun: "Request",
  display: {
    label: "Deterministically infer a zero-float MapSpec JSON program fr",
    description: "Deterministically infer a zero-float MapSpec JSON program from sample input and desired output JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/demo/infer",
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
