module.exports = {
  key: "post_v1_validate",
  noun: "Request",
  display: {
    label: "Run buyer-network pre-flight checks (Ariba, Coupa, Jaggaer, ",
    description: "Run buyer-network pre-flight checks (Ariba, Coupa, Jaggaer, Oracle)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/validate",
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
