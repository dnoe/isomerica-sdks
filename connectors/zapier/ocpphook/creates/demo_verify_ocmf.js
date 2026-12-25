module.exports = {
  key: "demo_verify_ocmf",
  noun: "Request",
  display: {
    label: "Unauthenticated Eichrecht OCMF signature & energy delta veri",
    description: "Unauthenticated Eichrecht OCMF signature & energy delta verifier (20 req/min)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ocpphook.dev/v1/demo/ocmf",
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
