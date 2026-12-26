module.exports = {
  key: "post_v1_verify",
  noun: "Request",
  display: {
    label: "Verify an EN16931 / XRechnung / Factur-X XML document",
    description: "Verify an EN16931 / XRechnung / Factur-X XML document",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://zughook.dev/v1/verify",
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
