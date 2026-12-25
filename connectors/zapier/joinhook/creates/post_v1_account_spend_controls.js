module.exports = {
  key: "post_v1_account_spend_controls",
  noun: "Request",
  display: {
    label: "Configure monthly spend cap cents and threshold alert webhoo",
    description: "Configure monthly spend cap cents and threshold alert webhook",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.joinhook.dev/v1/account/spend-controls",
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
