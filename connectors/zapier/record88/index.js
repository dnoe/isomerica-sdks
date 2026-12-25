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
    "post_v1_compile": require("./creates/post_v1_compile"),
    "post_v1_keys_recover": require("./creates/post_v1_keys_recover"),
    "post_v1_keys_recover_confirm": require("./creates/post_v1_keys_recover_confirm"),
    "post_v1_keys_rotate": require("./creates/post_v1_keys_rotate"),
    "post_v1_keys_sandbox": require("./creates/post_v1_keys_sandbox"),
  },
};
