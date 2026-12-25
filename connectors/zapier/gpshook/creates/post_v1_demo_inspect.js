module.exports = {
  key: "post_v1_demo_inspect",
  noun: "Request",
  display: {
    label: "Public hex/ASCII packet dissector for the web workbench",
    description: "Public hex/ASCII packet dissector for the web workbench",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.gpshook.dev/v1/demo/inspect",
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
