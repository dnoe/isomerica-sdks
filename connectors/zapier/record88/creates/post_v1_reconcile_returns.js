module.exports = {
  key: "post_v1_reconcile_returns",
  noun: "Request",
  display: {
    label: "Reconcile outbound pain.001 or NACHA payments against inboun",
    description: "Reconcile outbound pain.001 or NACHA payments against inbound pain.002, camt.054, or NACHA 799 returns",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/reconcile/returns",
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
