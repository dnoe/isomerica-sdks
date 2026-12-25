module.exports = {
  key: "post_v1_account_spend_controls",
  noun: "Request",
  display: {
    label: "Update monthly overage spend cap and threshold alert webhook",
    description: "Update monthly overage spend cap and threshold alert webhook",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/account/spend-controls",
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
