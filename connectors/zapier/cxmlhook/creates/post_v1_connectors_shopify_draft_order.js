module.exports = {
  key: "post_v1_connectors_shopify_draft_order",
  noun: "Request",
  display: {
    label: "Convert cXML OrderRequest or canonical JSON into Shopify Adm",
    description: "Convert cXML OrderRequest or canonical JSON into Shopify Admin Draft Order JSON (1 unit)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/connectors/shopify/draft-order",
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
