module.exports = {
  key: "validate_evnpost",
  noun: "Request",
  display: {
    label: "Validate and decode 12-digit UIC European Vehicle Number (Lu",
    description: "Validate and decode 12-digit UIC European Vehicle Number (Luhn) via body",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.railhook.dev/v1/evn/validate",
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
