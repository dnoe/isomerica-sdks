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
    "post_v1_parse": require("./creates/post_v1_parse"),
    "post_v1_lint": require("./creates/post_v1_lint"),
    "post_v1_redact": require("./creates/post_v1_redact"),
    "post_v1_compile": require("./creates/post_v1_compile"),
    "post_v1_reconcile_returns": require("./creates/post_v1_reconcile_returns"),
  },
};
