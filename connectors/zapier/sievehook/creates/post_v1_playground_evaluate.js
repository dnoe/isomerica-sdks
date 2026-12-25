module.exports = {
  key: "post_v1_playground_evaluate",
  noun: "Request",
  display: {
    label: "Dry-run AST filter rules and dedupe key extraction stateless",
    description: "Dry-run AST filter rules and dedupe key extraction statelessly",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.sievehook.dev/v1/playground/evaluate",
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
