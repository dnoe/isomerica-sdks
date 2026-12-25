const authentication = require("./authentication");
const webhookTrigger = require("./triggers/webhook");

module.exports = {
  version: require("./package.json").version,
  platformVersion: require("zapier-platform-core").version,
  authentication,
  triggers: {
    [webhookTrigger.key]: webhookTrigger,
  },
  creates: {
    "post_v1_connectors_shopify_cart_return": require("./creates/post_v1_connectors_shopify_cart_return"),
    "post_v1_connectors_shopify_draft_order": require("./creates/post_v1_connectors_shopify_draft_order"),
    "post_v1_connectors_woocommerce_cart_return": require("./creates/post_v1_connectors_woocommerce_cart_return"),
    "post_v1_connectors_woocommerce_order": require("./creates/post_v1_connectors_woocommerce_order"),
    "post_v1_demo_buyer_harness_roundtrip": require("./creates/post_v1_demo_buyer_harness_roundtrip"),
  },
};
