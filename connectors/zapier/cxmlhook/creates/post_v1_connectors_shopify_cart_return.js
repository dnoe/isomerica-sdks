module.exports = {
  key: "post_v1_connectors_shopify_cart_return",
  noun: "Request",
  display: {
    label: "Convert Shopify /cart.js JSON + punchout_token into a PunchO",
    description: "Convert Shopify /cart.js JSON + punchout_token into a PunchOut return payload (1 unit)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cxmlhook.dev/v1/connectors/shopify/cart-return",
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
