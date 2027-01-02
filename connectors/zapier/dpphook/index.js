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
    "post_v1_validate": require("./creates/post_v1_validate"),
    "post_v1_split": require("./creates/post_v1_split"),
    "post_v1_qr": require("./creates/post_v1_qr"),
    "post_v1_decode": require("./creates/post_v1_decode"),
    "post_v1_redact": require("./creates/post_v1_redact"),
  },
};
