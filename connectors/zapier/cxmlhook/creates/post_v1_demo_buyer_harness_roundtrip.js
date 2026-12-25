module.exports = {
  key: "post_v1_demo_buyer_harness_roundtrip",
  noun: "Request",
  display: {
    label: "Virtual Buyer Harness \u2014 simulate cart return, OrderRequest, ",
    description: "Virtual Buyer Harness \u2014 simulate cart return, OrderRequest, InvoiceDetailRequest + 3-way match, or custom XML audit",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/demo/buyer-harness/roundtrip",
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
