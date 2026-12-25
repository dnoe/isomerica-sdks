module.exports = {
  key: "post_v1_demo_labels",
  noun: "Request",
  display: {
    label: "Unauthenticated sandbox generator for 4x6 GS1-128 ZPL/PDF sh",
    description: "Unauthenticated sandbox generator for 4x6 GS1-128 ZPL/PDF shipping labels (0 units billed)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.x12hook.dev/v1/demo/labels",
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
