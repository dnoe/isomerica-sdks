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
    "post_v1_audit": require("./creates/post_v1_audit"),
    "post_v1_convert": require("./creates/post_v1_convert"),
    "post_v1_demo_awb": require("./creates/post_v1_demo_awb"),
    "post_v1_demo_inspect": require("./creates/post_v1_demo_inspect"),
    "post_v1_demo_pricing": require("./creates/post_v1_demo_pricing"),
  },
};
