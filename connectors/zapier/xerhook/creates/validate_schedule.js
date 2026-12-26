module.exports = {
  key: "validate_schedule",
  noun: "Request",
  display: {
    label: "Run DCMA 14-Point and USACE/DOT conformance diagnostics with",
    description: "Run DCMA 14-Point and USACE/DOT conformance diagnostics without task arrays",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/validate",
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
